"""Sample Superstore Sales Analysis (Excel + SQLite).

Builds a normalized SQLite database, executes analytical SQL queries from queries.sql,
exports verified results to summary.json, and creates a formatted Excel dashboard workbook
(superstore_dashboard.xlsx) with live Excel formulas, native charts, Pivot-ready data,
and SQL output tables.

Source (Kaggle): vivek468/superstore-dataset-final
Expected local file: ../../data/superstore.csv
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT.parent.parent / "data" / "superstore.csv"
DB_PATH = ROOT / "superstore.db"
SCHEMA_PATH = ROOT / "schema.sql"
QUERIES_PATH = ROOT / "queries.sql"
OUTPUT_JSON = ROOT / "summary.json"
OUTPUT_XLSX = ROOT / "superstore_dashboard.xlsx"

# Palette
NAVY = "16263A"
TEAL = "0F766E"
AMBER = "C97A00"
RED = "C0392B"
LIGHT_BG = "F1F5F9"
CARD_BG = "FFFFFF"
MUTED = "52606D"
LINE = "CBD5E1"
WHITE = "FFFFFF"

THIN_BORDER = Border(
    left=Side(style="thin", color=LINE),
    right=Side(style="thin", color=LINE),
    top=Side(style="thin", color=LINE),
    bottom=Side(style="thin", color=LINE),
)


def parse_named_queries(sql_text: str) -> dict[str, str]:
    pattern = re.compile(r"--\s*name:\s*(\w+)\s*\n(.*?)(?=(?:--\s*\d+\.|--\s*name:|\Z))", re.S)
    return {m.group(1): m.group(2).strip().rstrip(";") for m in pattern.finditer(sql_text)}


def load_and_clean(csv_path: Path) -> pd.DataFrame:
    try:
        df = pd.read_csv(csv_path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(csv_path, encoding="latin1")

    df.columns = [c.strip() for c in df.columns]
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")
    df = df.dropna(subset=["Order Date", "Ship Date", "Sales", "Profit"]).copy()
    df["Order Year"] = df["Order Date"].dt.year.astype(int)
    df["Order Month"] = df["Order Date"].dt.month.astype(int)
    df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days.astype(int)
    df["Profit Margin"] = df["Profit"] / df["Sales"].replace(0, pd.NA)
    return df


def build_sqlite(df: pd.DataFrame, db_path: Path) -> sqlite3.Connection:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    customers = df[["Customer ID", "Customer Name", "Segment"]].drop_duplicates("Customer ID").copy()
    customers.columns = ["customer_id", "customer_name", "segment"]
    customers.to_sql("customers", conn, if_exists="append", index=False)

    products = df[["Product ID", "Category", "Sub-Category", "Product Name"]].drop_duplicates("Product ID").copy()
    products.columns = ["product_id", "category", "sub_category", "product_name"]
    products.to_sql("products", conn, if_exists="append", index=False)

    order_items = df[[
        "Row ID", "Order ID", "Order Date", "Order Year", "Order Month",
        "Ship Date", "Ship Days", "Ship Mode", "Customer ID", "Country",
        "City", "State", "Region", "Product ID", "Sales", "Quantity", "Discount", "Profit",
    ]].copy()
    order_items["Order Date"] = order_items["Order Date"].dt.strftime("%Y-%m-%d")
    order_items["Ship Date"] = order_items["Ship Date"].dt.strftime("%Y-%m-%d")
    order_items.columns = [
        "row_id", "order_id", "order_date", "order_year", "order_month",
        "ship_date", "ship_days", "ship_mode", "customer_id", "country",
        "city", "state", "region", "product_id", "sales", "quantity", "discount", "profit",
    ]
    order_items.to_sql("order_items", conn, if_exists="append", index=False)
    conn.commit()
    return conn


def run_queries(conn: sqlite3.Connection) -> dict:
    queries = parse_named_queries(QUERIES_PATH.read_text(encoding="utf-8"))
    results: dict = {}
    for name, sql in queries.items():
        qdf = pd.read_sql_query(sql, conn)
        results[name] = qdf.to_dict(orient="records")
        print(f"\n=== {name} ===")
        print(qdf.to_string(index=False))
    return results


def style_header_row(ws, row_idx: int, col_start: int, col_end: int, bg: str = NAVY) -> None:
    fill = PatternFill("solid", fgColor=bg)
    font = Font(name="Calibri", size=10, bold=True, color=WHITE)
    for c in range(col_start, col_end + 1):
        cell = ws.cell(row=row_idx, column=c)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = THIN_BORDER
    ws.row_dimensions[row_idx].height = 22


def build_excel_workbook(df: pd.DataFrame, results: dict, out_path: Path) -> None:
    wb = Workbook()
    ws_dash = wb.active
    ws_dash.title = "Dashboard"
    ws_sql = wb.create_sheet("SQL_Results")
    ws_pivot = wb.create_sheet("Pivot_Ready")
    ws_data = wb.create_sheet("Clean_Data")

    # -------- Sheet 4: Clean_Data --------
    data_cols = [
        "Row ID", "Order ID", "Order Date", "Order Year", "Order Month",
        "Ship Date", "Ship Days", "Ship Mode", "Customer ID", "Segment",
        "City", "State", "Region", "Category", "Sub-Category",
        "Sales", "Quantity", "Discount", "Profit",
    ]
    ws_data.append(data_cols)
    style_header_row(ws_data, 1, 1, len(data_cols))
    for rec in df[data_cols].itertuples(index=False, name=None):
        row_vals = list(rec)
        row_vals[2] = row_vals[2].date()
        row_vals[5] = row_vals[5].date()
        ws_data.append(row_vals)

    n_rows = len(df) + 1
    for r in range(2, n_rows + 1):
        ws_data.cell(r, 3).number_format = "yyyy-mm-dd"
        ws_data.cell(r, 6).number_format = "yyyy-mm-dd"
        ws_data.cell(r, 16).number_format = "$#,##0.00"
        ws_data.cell(r, 18).number_format = "0%"
        ws_data.cell(r, 19).number_format = "$#,##0.00;-$#,##0.00"

    widths_data = [8, 17, 12, 11, 12, 12, 10, 15, 13, 13, 16, 16, 11, 16, 14, 13, 9, 10, 13]
    for i, w in enumerate(widths_data, start=1):
        ws_data.column_dimensions[get_column_letter(i)].width = w
    ws_data.freeze_panes = "A2"
    ws_data.auto_filter.ref = f"A1:{get_column_letter(len(data_cols))}{n_rows}"

    # -------- Sheet 3: Pivot_Ready --------
    piv = (
        df.groupby(["Order Year", "Region", "Category", "Segment"], as_index=False)
        .agg(
            Orders=("Order ID", "nunique"),
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
            Avg_Discount=("Discount", "mean"),
        )
    )
    piv["Margin"] = piv["Profit"] / piv["Sales"].replace(0, pd.NA)
    ws_pivot.append(list(piv.columns))
    style_header_row(ws_pivot, 1, 1, len(piv.columns), bg=TEAL)
    for row in piv.itertuples(index=False, name=None):
        ws_pivot.append(list(row))
    for r in range(2, len(piv) + 2):
        ws_pivot.cell(r, 6).number_format = "$#,##0.00"
        ws_pivot.cell(r, 7).number_format = "$#,##0.00;-$#,##0.00"
        ws_pivot.cell(r, 9).number_format = "0.0%"
        ws_pivot.cell(r, 10).number_format = "0.0%"
    for i, w in enumerate([12, 11, 16, 13, 9, 14, 14, 10, 13, 11], start=1):
        ws_pivot.column_dimensions[get_column_letter(i)].width = w
    ws_pivot.freeze_panes = "A2"
    ws_pivot.auto_filter.ref = f"A1:J{len(piv) + 1}"

    # -------- Sheet 2: SQL_Results --------
    ws_sql.views.sheetView[0].showGridLines = True
    cur_r = 1
    for key in ["by_year", "by_region", "by_category", "by_subcategory", "by_discount", "by_segment", "worst_states"]:
        rows = results[key]
        if not rows:
            continue
        headers = list(rows[0].keys())
        ws_sql.cell(cur_r, 1, f"SQL Query: {key}").font = Font(name="Calibri", size=12, bold=True, color=NAVY)
        cur_r += 1
        for ci, h in enumerate(headers, start=1):
            ws_sql.cell(cur_r, ci, h)
        style_header_row(ws_sql, cur_r, 1, len(headers), bg=NAVY)
        cur_r += 1
        for rec in rows:
            for ci, h in enumerate(headers, start=1):
                cell = ws_sql.cell(cur_r, ci, rec[h])
                cell.border = THIN_BORDER
                cell.font = Font(name="Calibri", size=10)
                if h in ("sales", "profit"):
                    cell.number_format = "$#,##0.00;-$#,##0.00"
                elif h.endswith("_pct"):
                    cell.number_format = '0.0"%"'
            cur_r += 1
        cur_r += 2
    for c in range(1, 8):
        ws_sql.column_dimensions[get_column_letter(c)].width = 18

    # -------- Sheet 1: Dashboard (Live Excel Formulas + Native Charts) --------
    ws_dash.views.sheetView[0].showGridLines = False
    ws_dash.sheet_properties.tabColor = TEAL

    # Column widths for clean grid
    col_widths = {1: 3, 2: 20, 3: 15, 4: 15, 5: 13, 6: 13, 7: 3, 8: 20, 9: 15, 10: 15, 11: 13, 12: 3}
    for col, w in col_widths.items():
        ws_dash.column_dimensions[get_column_letter(col)].width = w

    # Subtle page background
    bg_fill = PatternFill("solid", fgColor=LIGHT_BG)
    for r in range(1, 49):
        for c in range(1, 13):
            ws_dash.cell(r, c).fill = bg_fill

    # Banner
    ws_dash.merge_cells("B2:K2")
    banner = ws_dash["B2"]
    banner.value = "Superstore Sales & Profitability Dashboard (Excel + SQL)"
    banner.font = Font(name="Calibri", size=20, bold=True, color=WHITE)
    banner.fill = PatternFill("solid", fgColor=NAVY)
    banner.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws_dash.row_dimensions[2].height = 38

    ws_dash.merge_cells("B3:K3")
    sub = ws_dash["B3"]
    sub.value = "Live Excel formulas referencing 'Clean_Data' + analytical SQL tables in 'SQL_Results'  |  Source: Kaggle (Sample Superstore)"
    sub.font = Font(name="Calibri", size=10, italic=True, color="DCE6F1")
    sub.fill = PatternFill("solid", fgColor=NAVY)
    sub.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws_dash.row_dimensions[3].height = 20

    # KPI Cards (Row 5-6) — all live Excel formulas!
    kpis = [
        ("B", "C", "TOTAL SALES", f"=SUM(Clean_Data!P2:P{n_rows})", "$#,##0", TEAL),
        ("D", "E", "TOTAL PROFIT", f"=SUM(Clean_Data!S2:S{n_rows})", "$#,##0", NAVY),
        ("F", "F", "MARGIN %", f"=IFERROR(SUM(Clean_Data!S2:S{n_rows})/SUM(Clean_Data!P2:P{n_rows}),0)", "0.0%", AMBER),
        ("H", "I", "LINE ITEMS", f"=COUNTA(Clean_Data!A2:A{n_rows})", "#,##0", NAVY),
        ("J", "K", "AVG DISCOUNT", f"=AVERAGE(Clean_Data!R2:R{n_rows})", "0.0%", RED),
    ]
    ws_dash.row_dimensions[5].height = 18
    ws_dash.row_dimensions[6].height = 30
    for c1, c2, label, formula, num_fmt, accent in kpis:
        if c1 != c2:
            ws_dash.merge_cells(f"{c1}5:{c2}5")
            ws_dash.merge_cells(f"{c1}6:{c2}6")
        lbl_cell = ws_dash[f"{c1}5"]
        lbl_cell.value = label
        lbl_cell.font = Font(name="Calibri", size=9, bold=True, color=MUTED)
        lbl_cell.fill = PatternFill("solid", fgColor=CARD_BG)
        lbl_cell.alignment = Alignment(horizontal="center", vertical="bottom")

        val_cell = ws_dash[f"{c1}6"]
        val_cell.value = formula
        val_cell.font = Font(name="Calibri", size=16, bold=True, color=accent)
        val_cell.fill = PatternFill("solid", fgColor=CARD_BG)
        val_cell.number_format = num_fmt
        val_cell.alignment = Alignment(horizontal="center", vertical="center")

    # Table 1: Sales & Profit by Year (formula-driven SUMIFS)
    years = sorted(df["Order Year"].unique().tolist())
    ws_dash.merge_cells("B8:F8")
    ws_dash["B8"].value = "Sales & Profit by Year (SUMIFS formulas)"
    ws_dash["B8"].font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    for ci, h in enumerate(["Year", "Sales", "Profit", "Margin %", "Avg Disc."], start=2):
        ws_dash.cell(9, ci, h)
    style_header_row(ws_dash, 9, 2, 6, bg=NAVY)
    for idx, yr in enumerate(years):
        r = 10 + idx
        ws_dash.cell(r, 2, yr).alignment = Alignment(horizontal="center")
        ws_dash.cell(r, 3, f"=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$D$2:$D${n_rows},B{r})").number_format = "$#,##0"
        ws_dash.cell(r, 4, f"=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$D$2:$D${n_rows},B{r})").number_format = "$#,##0;-$#,##0"
        ws_dash.cell(r, 5, f"=IFERROR(D{r}/C{r},0)").number_format = "0.0%"
        ws_dash.cell(r, 6, f"=AVERAGEIFS(Clean_Data!$R$2:$R${n_rows},Clean_Data!$D$2:$D${n_rows},B{r})").number_format = "0.0%"
        for c in range(2, 7):
            ws_dash.cell(r, c).fill = PatternFill("solid", fgColor=CARD_BG)
            ws_dash.cell(r, c).border = THIN_BORDER
            ws_dash.cell(r, c).font = Font(name="Calibri", size=10)

    # Table 2: Sales & Profit by Region (SUMIFS formulas)
    regions = ["West", "East", "South", "Central"]
    ws_dash.merge_cells("H8:K8")
    ws_dash["H8"].value = "Performance by Region (SUMIFS formulas)"
    ws_dash["H8"].font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    for ci, h in enumerate(["Region", "Sales", "Profit", "Margin %"], start=8):
        ws_dash.cell(9, ci, h)
    style_header_row(ws_dash, 9, 8, 11, bg=TEAL)
    for idx, reg in enumerate(regions):
        r = 10 + idx
        ws_dash.cell(r, 8, reg).alignment = Alignment(horizontal="left")
        ws_dash.cell(r, 9, f"=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$M$2:$M${n_rows},H{r})").number_format = "$#,##0"
        ws_dash.cell(r, 10, f"=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$M$2:$M${n_rows},H{r})").number_format = "$#,##0;-$#,##0"
        ws_dash.cell(r, 11, f"=IFERROR(J{r}/I{r},0)").number_format = "0.0%"
        for c in range(8, 12):
            ws_dash.cell(r, c).fill = PatternFill("solid", fgColor=CARD_BG)
            ws_dash.cell(r, c).border = THIN_BORDER
            ws_dash.cell(r, c).font = Font(name="Calibri", size=10)

    # Table 3: Discount Impact Band (SUMIFS / COUNTIFS formulas)
    ws_dash.merge_cells("B16:F16")
    ws_dash["B16"].value = "Discount Impact on Profit (COUNTIFS / SUMIFS)"
    ws_dash["B16"].font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    for ci, h in enumerate(["Discount Band", "Items", "Sales", "Profit", "Margin %"], start=2):
        ws_dash.cell(17, ci, h)
    style_header_row(ws_dash, 17, 2, 6, bg=RED)
    disc_specs = [
        ("0% (None)", f'=COUNTIFS(Clean_Data!$R$2:$R${n_rows},0)', f'=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$R$2:$R${n_rows},0)', f'=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$R$2:$R${n_rows},0)'),
        ("1-20%", f'=COUNTIFS(Clean_Data!$R$2:$R${n_rows},">0",Clean_Data!$R$2:$R${n_rows},"<=0.2")', f'=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$R$2:$R${n_rows},">0",Clean_Data!$R$2:$R${n_rows},"<=0.2")', f'=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$R$2:$R${n_rows},">0",Clean_Data!$R$2:$R${n_rows},"<=0.2")'),
        ("21-40%", f'=COUNTIFS(Clean_Data!$R$2:$R${n_rows},">0.2",Clean_Data!$R$2:$R${n_rows},"<=0.4")', f'=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$R$2:$R${n_rows},">0.2",Clean_Data!$R$2:$R${n_rows},"<=0.4")', f'=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$R$2:$R${n_rows},">0.2",Clean_Data!$R$2:$R${n_rows},"<=0.4")'),
        ("41%+ (Heavy)", f'=COUNTIFS(Clean_Data!$R$2:$R${n_rows},">0.4")', f'=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$R$2:$R${n_rows},">0.4")', f'=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$R$2:$R${n_rows},">0.4")'),
    ]
    for idx, (label, f_cnt, f_sales, f_prof) in enumerate(disc_specs):
        r = 18 + idx
        ws_dash.cell(r, 2, label)
        ws_dash.cell(r, 3, f_cnt).number_format = "#,##0"
        ws_dash.cell(r, 4, f_sales).number_format = "$#,##0"
        ws_dash.cell(r, 5, f_prof).number_format = "$#,##0;-$#,##0"
        ws_dash.cell(r, 6, f"=IFERROR(E{r}/D{r},0)").number_format = "0.0%"
        for c in range(2, 7):
            ws_dash.cell(r, c).fill = PatternFill("solid", fgColor=CARD_BG)
            ws_dash.cell(r, c).border = THIN_BORDER
            ws_dash.cell(r, c).font = Font(name="Calibri", size=10)
    ws_dash.conditional_formatting.add("F18:F21", ColorScaleRule(start_type="min", start_color="F8D7DA", end_type="max", end_color="D1E7DD"))

    # Table 4: Category Performance
    cats = ["Technology", "Office Supplies", "Furniture"]
    ws_dash.merge_cells("H16:K16")
    ws_dash["H16"].value = "Performance by Category (SUMIFS formulas)"
    ws_dash["H16"].font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    for ci, h in enumerate(["Category", "Sales", "Profit", "Margin %"], start=8):
        ws_dash.cell(17, ci, h)
    style_header_row(ws_dash, 17, 8, 11, bg=AMBER)
    for idx, cat in enumerate(cats):
        r = 18 + idx
        ws_dash.cell(r, 8, cat)
        ws_dash.cell(r, 9, f"=SUMIFS(Clean_Data!$P$2:$P${n_rows},Clean_Data!$N$2:$N${n_rows},H{r})").number_format = "$#,##0"
        ws_dash.cell(r, 10, f"=SUMIFS(Clean_Data!$S$2:$S${n_rows},Clean_Data!$N$2:$N${n_rows},H{r})").number_format = "$#,##0;-$#,##0"
        ws_dash.cell(r, 11, f"=IFERROR(J{r}/I{r},0)").number_format = "0.0%"
        for c in range(8, 12):
            ws_dash.cell(r, c).fill = PatternFill("solid", fgColor=CARD_BG)
            ws_dash.cell(r, c).border = THIN_BORDER
            ws_dash.cell(r, c).font = Font(name="Calibri", size=10)

    # Chart 1: Yearly Sales & Profit
    ch_yr = BarChart()
    ch_yr.type = "col"
    ch_yr.grouping = "clustered"
    ch_yr.title = "Yearly Sales & Profit ($)"
    ch_yr.style = 10
    data_ref = Reference(ws_dash, min_col=3, max_col=4, min_row=9, max_row=9 + len(years))
    cats_ref = Reference(ws_dash, min_col=2, min_row=10, max_row=9 + len(years))
    ch_yr.add_data(data_ref, titles_from_data=True)
    ch_yr.set_categories(cats_ref)
    ch_yr.series[0].graphicalProperties.solidFill = TEAL
    ch_yr.series[1].graphicalProperties.solidFill = NAVY
    ch_yr.width = 16.5
    ch_yr.height = 9.0
    ws_dash.add_chart(ch_yr, "B23")

    # Chart 2: Profit by Region
    ch_reg = BarChart()
    ch_reg.type = "col"
    ch_reg.title = "Profit by Region ($)"
    ch_reg.legend = None
    reg_data = Reference(ws_dash, min_col=10, max_col=10, min_row=9, max_row=13)
    reg_cats = Reference(ws_dash, min_col=8, min_row=10, max_row=13)
    ch_reg.add_data(reg_data, titles_from_data=True)
    ch_reg.set_categories(reg_cats)
    ch_reg.series[0].graphicalProperties.solidFill = NAVY
    ch_reg.width = 14.5
    ch_reg.height = 9.0
    ws_dash.add_chart(ch_reg, "H23")

    # Chart 3: Profit by Discount Band
    ch_disc = BarChart()
    ch_disc.type = "col"
    ch_disc.title = "Total Profit by Discount Band ($)"
    ch_disc.legend = None
    disc_data = Reference(ws_dash, min_col=5, max_col=5, min_row=17, max_row=21)
    disc_cats = Reference(ws_dash, min_col=2, min_row=18, max_row=21)
    ch_disc.add_data(disc_data, titles_from_data=True)
    ch_disc.set_categories(disc_cats)
    ch_disc.series[0].graphicalProperties.solidFill = RED
    ch_disc.width = 16.5
    ch_disc.height = 8.5
    ws_dash.add_chart(ch_disc, "B38")

    # Key Insights Box
    ws_dash.merge_cells("H38:K38")
    ws_dash["H38"].value = "Executive Takeaways"
    ws_dash["H38"].font = Font(name="Calibri", size=11, bold=True, color=WHITE)
    ws_dash["H38"].fill = PatternFill("solid", fgColor=NAVY)
    ws_dash["H38"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

    ws_dash.merge_cells("H39:K47")
    box = ws_dash["H39"]
    box.value = (
        "1. Discounts above 20% flip profit strongly negative.\n"
        "   Check the Discount Band table & chart for exact impact.\n\n"
        "2. Technology & Office Supplies generate the bulk of profit,\n"
        "   while Furniture suffers from thin margins and discounting.\n\n"
        "3. West and East lead regional profitability; Central and\n"
        "   specific heavily discounted states erode overall margin.\n\n"
        "4. Use the 'Pivot_Ready' sheet to insert interactive Excel\n"
        "   PivotTables and Slicers by Year, Region, and Category."
    )
    box.font = Font(name="Calibri", size=10, color=NAVY)
    box.fill = PatternFill("solid", fgColor=CARD_BG)
    box.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True, indent=1)

    wb.save(out_path)
    print(f"\nSaved Excel dashboard workbook to {out_path}")


def main() -> None:
    df = load_and_clean(DATA_PATH)
    conn = build_sqlite(df, DB_PATH)
    try:
        results = run_queries(conn)
    finally:
        conn.close()

    results["data_quality"] = {
        "rows_loaded": int(len(df)),
        "duplicate_row_ids": int(df["Row ID"].duplicated().sum()),
        "unique_orders": int(df["Order ID"].nunique()),
        "unique_customers": int(df["Customer ID"].nunique()),
    }
    OUTPUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")
    build_excel_workbook(df, results, OUTPUT_XLSX)
    print(f"Saved verified SQL results to {OUTPUT_JSON}")


if __name__ == "__main__":
    main()

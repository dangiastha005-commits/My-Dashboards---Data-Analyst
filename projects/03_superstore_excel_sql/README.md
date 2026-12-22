# Sample Superstore Sales & Profit Analysis (Excel + SQL)

- **Source (Kaggle):** `vivek468/superstore-dataset-final` (9,994 line items across 5,009 orders, 2015–2018)
- **Stack:** Microsoft Excel (live `SUMIFS`/`COUNTIFS`/`AVERAGEIFS` formulas, conditional formatting, native charts, Pivot-ready data) · SQL (`sqlite3` JOINs, CTEs, `LAG() OVER`) · HTML/SVG Dashboard
- **Deliverables:**
  - Excel Dashboard Workbook: [`superstore_dashboard.xlsx`](superstore_dashboard.xlsx)
  - Web Story Dashboard: [`../../dashboards/superstore_excel_sql_dashboard.html`](../../dashboards/superstore_excel_sql_dashboard.html)

## Excel Workbook Sheets (`superstore_dashboard.xlsx`)
1. **`Dashboard`** — KPI cards powered by live Excel formulas, formula-driven Year/Region/Category/Discount tables, conditional formatting, **3 native Excel charts**, and Executive Takeaways
2. **`SQL_Results`** — Formatted outputs of every analytical SQL query in `queries.sql`
3. **`Pivot_Ready`** — Pre-aggregated Year × Region × Category × Segment summary ready for Excel PivotTables & Slicers
4. **`Clean_Data`** — All 9,994 cleaned order lines with AutoFilter, frozen header, and number formats

## Key Results (Verified identically in SQLite & recalculated Excel formulas)
- **$2,297,200.86 total sales**, **$286,397.02 total profit** (**12.47% margin**), **5,009 orders**, **793 customers**
- **Discounts >20% destroyed $135,376 in profit:**
  - 0% discount: $320,987.60 profit (29.51% margin)
  - 1–20%: $100,785.47 profit (11.91% margin)
  - 21–40%: -$35,817.47 loss (-15.30% margin)
  - 41%+: -$99,558.59 loss (-77.40% margin)
- **Loss-making sub-categories:** Tables (-$17,725), Bookcases (-$3,473), Supplies (-$1,189)
- **Top loss-making states:** Texas (-$25,729, 37.0% avg discount), Ohio (-$16,971), Pennsylvania (-$15,560), Illinois (-$12,608, 39.0% avg discount)

## Run Locally
Place the CSV at `../../data/superstore.csv`, then run:
```bash
python build_excel_and_sql.py
```

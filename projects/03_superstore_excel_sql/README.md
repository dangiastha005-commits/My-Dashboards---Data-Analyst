# Sample Superstore Sales & Profit Analysis (Excel + SQL)

- **Source (Kaggle):** `vivek468/superstore-dataset-final` (9,994 line items across 5,009 orders, 2015–2018)
- **Stack:** Microsoft Excel (live `SUMIFS` / `COUNTIFS` / `AVERAGEIFS` formulas, conditional formatting, native charts, Pivot-ready summary) · SQL (`sqlite3` JOINs, CTEs, `LAG() OVER`) · Python (`pandas`, `openpyxl`) · HTML/SVG Dashboard
- **Deliverables:**
  - Excel Dashboard Workbook: [`superstore_dashboard.xlsx`](superstore_dashboard.xlsx)
  - Web Story Dashboard: [`../../dashboards/superstore_excel_sql_dashboard.html`](../../dashboards/superstore_excel_sql_dashboard.html)

## Business Problem
Top-line sales climbed **51%** from $484K (2015) to $733K (2018), making the business look healthy. Underneath, aggressive discounting and specific loss-making products erase **over $135K in profit** and compress Furniture margins to just **2.49%**.

## Dashboard Goal
Combine reproducible SQL reporting with an interactive Excel workbook so sales and finance teams can trace regional profitability, category margins, and exact discount break-even thresholds.

## Excel Workbook Sheets (`superstore_dashboard.xlsx`)
1. **`Dashboard`** — KPI cards driven by live Excel formulas (`SUM`, `AVERAGE`, `COUNTA`, `IFERROR`), formula-driven Year / Region / Category / Discount tables (`SUMIFS`, `COUNTIFS`, `AVERAGEIFS`), conditional formatting, **3 native Excel charts**, and Executive Takeaways
2. **`SQL_Results`** — Formatted outputs of every analytical SQL query in `queries.sql`
3. **`Pivot_Ready`** — Pre-aggregated Year × Region × Category × Segment table ready for Excel PivotTables & Slicers
4. **`Clean_Data`** — All 9,994 cleaned order lines with AutoFilter, frozen header row, and currency/date/percent formatting

## Key Findings (Verified identically in SQLite & recalculated Excel formulas)
- **Headline KPIs:** **$2,297,200.86 sales** · **$286,397.02 profit** · **12.47% margin** · **5,009 orders** · **793 customers** · **9,994 line items** · $458.61 AOV · 15.62% avg discount · 4.0 avg ship days.
- **Yearly growth:** Sales grew from $484.2K (2015) → $470.5K (-2.8%, 2016) → $609.2K (+29.5%, 2017) → $733.2K (+20.4%, 2018); margin peaked at **13.43%** in 2017.
- **Discount erosion (core finding):**
  - `0%` discount (4,798 items): **+$320,987.60 profit** (`29.51%` margin)
  - `1–20%` (3,803 items): **+$100,785.47 profit** (`11.91%` margin)
  - `21–40%` (460 items): **-$35,817.47 loss** (`-15.30%` margin)
  - `41%+` (933 items): **-$99,558.59 loss** (`-77.40%` margin)
  - Combined losses above 20% discount = **$135,376.06**.
- **Regional performance:** West leads (**$108.4K profit**, 14.94% margin, 10.9% avg discount), East ($91.5K, 13.48%), South ($46.7K, 11.93%), while Central trails (**$39.7K**, 7.92% margin, **24.0% avg discount**).
- **Category & sub-category:** Technology (**$145.5K**, 17.40% margin) and Office Supplies ($122.5K, 17.04%) drive profit; Furniture earns only **$18.5K (2.49%)**. Worst sub-categories: **Tables (-$17,725)**, **Bookcases (-$3,473)**, **Supplies (-$1,189)**; best: **Copiers (+$55,618, 37.2% margin)**.
- **Worst loss-making states:** Texas (**-$25,729**, 37.0% avg discount), Ohio (-$16,971), Pennsylvania (-$15,560), Illinois (-$12,608, 39.0% avg discount), North Carolina (-$7,491), Colorado (-$6,528).

## Business Impact (Illustrative)
- Capping or reviewing discounts above 20% protects up to **$135K** in profit (while monitoring volume sensitivity).
- Focusing margin controls on November ($352K sales) and December ($325K sales) yields the largest Q4 payoff.

## Files in This Folder
- `schema.sql` — Normalized SQLite schema (`customers`, `products`, `order_items`)
- `queries.sql` — 9 analytical SQL queries (CTEs, `JOIN`s, `LAG() OVER`, discount erosion, loss-making states)
- `build_excel_and_sql.py` — Builds SQLite DB, executes all queries, exports `summary.json`, and creates `superstore_dashboard.xlsx`
- `superstore_dashboard.xlsx` — Recalculated Excel dashboard workbook
- `summary.json` — Verified query outputs powering the web dashboard

## How to Run Locally
1. Place `superstore.csv` at `../../data/superstore.csv`.
2. Install dependencies (`pip install pandas openpyxl`) and run:
   ```bash
   python build_excel_and_sql.py
   ```

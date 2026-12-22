# Retail Sales 2023: Where the Money Really Comes From

- **Type:** Exploratory story dashboard
- **Stack:** Python (Pandas) for cleaning & analysis · HTML, CSS & vanilla JavaScript (inline SVG charts)
- **Dashboard:** [`../../dashboards/retail_dashboard.html`](../../dashboards/retail_dashboard.html)

## Dataset Scope
- **1,000 synthetic retail transactions** from 1 Jan 2023 to 1 Jan 2024 across **Beauty, Clothing, and Electronics** (1,000 unique customer IDs).
- Columns: `Transaction ID`, `Date`, `Customer ID`, `Gender`, `Age`, `Product Category`, `Quantity`, `Price per Unit`, `Total Amount`.

## Business Problem
On the surface, categories, genders, and age groups look evenly balanced—hiding three underlying risks: monthly revenue swings by **more than 2×**, revenue heavily depends on a subset of high-priced items, and **no customer returns** for a second purchase.

## Dashboard Goal
Show leaders in about two minutes which sales actually drive revenue, when demand rises and falls, and who buys what—so marketing and inventory budgets focus on the highest-value levers.

## Key Visuals
1. **Monthly revenue bar chart (2023)** — Seasonality across the year (single 1 Jan 2024 order excluded)
2. **Transaction vs. revenue share by price level** — Premium (300 or 500) vs. low-priced (25–50)
3. **Revenue by basket size** — 1 to 4 items per transaction
4. **Age group × category revenue heatmap table** — Strongest category per cohort
5. **Revenue by day of the week** — Peak vs. slowest days

## Key Insights
- **Headline KPIs:** $456K total revenue · 1,000 transactions · $456 average order value · 1,000 unique customers.
- **Premium concentration:** 396 sales of items priced 300 or 500 (**39.6%**) bring in **$403K (88.4% of revenue)**; the other 604 sales bring in just $53K (11.6%).
- **Price, not demographics, drives order value:** Price per unit correlates strongly with order value (`0.85`), while age barely does (`-0.06`).
- **Bigger baskets multiply revenue:** 4-item orders bring in **$186K (41% of revenue)** vs. $45K for 1-item, $81K for 2-item, and $144K for 3-item orders.
- **Zero repeat buyers:** All 1,000 transactions come from unique customers (likely synthetic design, though retention would be the top real-world metric to track).
- **Seasonality & timing:** Q2 ($124K) and Q4 ($126K) lead; Q3 ($96K) trails. May ($53K) and October ($47K) peak; September ($24K) and March ($29K) dip. Saturday ($79K) earns nearly 50% more than Thursday ($54K).
- **Age preferences:** Ages 25–34 lead in Clothing ($42K), 55+ in Electronics ($38K), and 45–54 in Beauty ($36K); ages 18–24 spend least overall ($75K).

## Business Impact (Illustrative)
- Moving **60 of 604** low-priced buyers up to a premium item: **+$56K (~12% lift)**.
- Winning back **1 in 10 customers** for one average order: **+$46K (~10% lift)**.
- Targeted campaigns for September, March, and weekends to smooth demand.

## Notes
- Synthetic dataset; `$` is used for readability (currency is not specified in the raw file).
- Raw CSV data and analysis notebook/script are not stored in this repository.

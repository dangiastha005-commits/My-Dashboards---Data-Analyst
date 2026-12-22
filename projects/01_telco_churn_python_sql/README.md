# Telco Customer Churn Analysis (Python + SQL)

- **Source (Kaggle):** `blastchar/telco-customer-churn` (IBM Telco Customer Churn, 7,043 rows)
- **Stack:** Python (`pandas`, `sqlite3`) · SQL (CTEs, JOINs, `CASE`, `RANK() OVER`) · HTML/SVG Dashboard
- **Dashboard:** [`../../dashboards/telco_churn_dashboard.html`](../../dashboards/telco_churn_dashboard.html)

## Files
- `schema.sql` — Normalized 3-table SQLite schema (`customers`, `services`, `billing`)
- `queries.sql` — 8 analytical SQL queries including MRR-at-risk segmentation
- `analysis.py` — Data cleaning (fixes 11 blank `TotalCharges` rows), SQLite build, SQL execution, and `summary.json` export
- `summary.json` — Verified query outputs used to build the dashboard

## Key Results
- **7,043 customers**, **1,869 churned (26.54%)**, **$139,130.85 MRR lost** (30.5% of $456,116.60 total MRR)
- **Month-to-month contracts:** 42.71% churn, representing **86.86%** of all lost MRR ($120,847.10)
- **Tenure 0–6 months:** 52.94% churn vs. 9.51% at 49–72 months
- **Fiber optic without Tech Support:** 49.37% churn vs. 22.63% with Tech Support
- **#1 risk segment:** Month-to-month + Fiber optic + 0–12 mo → **70.20% churn** ($53,178.30 lost MRR)

## Run Locally
Place the CSV at `../../data/telco_churn.csv`, then run:
```bash
python analysis.py
```

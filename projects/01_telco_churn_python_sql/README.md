# Telco Customer Churn Analysis (Python + SQL)

- **Source (Kaggle):** `blastchar/telco-customer-churn` (IBM Telco Customer Churn, 7,043 subscribers)
- **Stack:** Python (`pandas`, `sqlite3`) · SQL (CTEs, JOINs, `CASE`, `RANK() OVER`) · HTML/SVG Dashboard
- **Dashboard:** [`../../dashboards/telco_churn_dashboard.html`](../../dashboards/telco_churn_dashboard.html)

## Business Problem
One in four subscribers leaves, costing **$139.1K in monthly recurring revenue (30.5% of total $456.1K MRR)**. Retention offers are wasted unless the business pinpoints which contract types, tenure windows, service gaps, and payment methods drive the loss.

## Dashboard Goal
Segment churn risk across three normalized SQL tables (`customers`, `services`, `billing`) so retention teams can focus budgets on the exact cohorts leaking the most recurring revenue.

## Data Engineering & Quality Notes
- Loaded 7,043 subscriber records with **0 duplicate customer IDs**.
- Identified and fixed **11 blank `TotalCharges` entries** belonging to brand-new customers (`tenure = 0`), imputed as `0.0`.
- Engineered `tenure_band` (`0–6`, `7–12`, `13–24`, `25–48`, `49–72` mo) and `addon_count` (count of `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, and `TechSupport`).

## Key Findings
- **Headline KPIs:** 7,043 customers · **1,869 churned (26.54%)** · $456,116.60 total MRR · **$139,130.85 lost MRR (30.5%)** · avg tenure 32.4 mo.
- **Contract type:** Month-to-month churns at **42.71%** and drives **86.86% of lost MRR ($120,847.10)**, vs. 11.27% (One year) and 2.83% (Two year).
- **Tenure cohort:** Churn peaks at **52.94%** in months 0–6, drops to 35.89% in months 7–12, and falls to **9.51%** at 49–72 months.
- **Internet & Tech Support:** Fiber optic without Tech Support loses **49.37%** (1,101 customers); Fiber optic *with* Tech Support drops to **22.63%**.
- **Payment method:** Electronic check churns at **45.29%** ($84,288.75 lost MRR) vs. 15.24% (automatic credit card) and 16.71% (automatic bank transfer).
- **Protection add-ons:** Churn declines steadily from **38.85%** (1 add-on) to **23.76%** (2), **12.43%** (3), and **5.32%** (4 add-ons).
- **#1 MRR risk segment (SQL CTE + `RANK()`):** Month-to-month + Fiber optic + 0–12 mo tenure → 916 customers, 643 churned (**70.20% churn**, **$53,178.30 lost MRR**).

## Business Impact (Illustrative)
- Retaining **25%** of churned MRR in the #1 risk segment preserves ~$13.3K/month (**~$159K/year**).
- Shifting month-to-month Fiber customers toward 1-year plans targets 87% of lost MRR.
- Promoting autopay and bundled Tech Support directly addresses the largest service and billing churn drivers.

## Files in This Folder
- `schema.sql` — Normalized 3-table SQLite schema (`customers`, `services`, `billing`)
- `queries.sql` — 8 analytical SQL queries (CTEs, `JOIN`s, `CASE`, `UNION ALL`, `RANK() OVER`)
- `analysis.py` — Data cleaning, SQLite build, query execution, and `summary.json` export
- `summary.json` — Verified query outputs powering the dashboard

## How to Run Locally
1. Place `telco_churn.csv` at `../../data/telco_churn.csv`.
2. Install `pandas` (`pip install pandas`) and run:
   ```bash
   python analysis.py
   ```

# Dashboards Directory

All six self-contained, story-driven HTML dashboards live in this folder. Each file uses pure HTML, CSS, and vanilla JavaScript with inline SVG charts—no build step, server, or external charting library is required.

All dashboards follow the same **6-part narrative structure**:
1. Introduction & KPIs
2. The Business Problem
3. The Dashboard's Goal
4. Key Visuals
5. Insights
6. Business Impact

## Available Dashboards

| # | Dashboard | Stack | Dataset | Project README |
|---|---|---|---|---|
| 1 | [Telco Customer Churn](telco_churn_dashboard.html) | Python · SQL (SQLite) | Kaggle (`blastchar/telco-customer-churn`, 7,043 rows) | [README](../projects/01_telco_churn_python_sql/README.md) |
| 2 | [Netflix Catalog Strategy](netflix_catalog_dashboard.html) | Python · SQL (SQLite) | Kaggle (`shivamb/netflix-shows`, 7,787 titles) | [README](../projects/02_netflix_catalog_python_sql/README.md) |
| 3 | [Superstore Sales & Profit](superstore_excel_sql_dashboard.html) | Excel · SQL (SQLite) | Kaggle (`vivek468/superstore-dataset-final`, 9,994 lines) | [README](../projects/03_superstore_excel_sql/README.md) |
| 4 | [Retail Sales 2023](retail_dashboard.html) | Python (Pandas) · HTML/SVG | Synthetic retail dataset (1,000 transactions) | [README](../projects/04_retail_sales_2023/README.md) |
| 5 | [Medical Insurance Costs](insurance_dashboard.html) | Python (Pandas) · HTML/SVG | Medical insurance dataset (1,338 records) | [README](../projects/05_medical_insurance_costs/README.md) |
| 6 | [India Air Quality (1987–2015)](air_quality_dashboard.html) | Python (Pandas) · HTML/SVG | India air monitoring data (435,742 readings) | [README](../projects/06_india_air_quality/README.md) |

## How to View
- **Locally:** Open [`../index.html`](../index.html) or any `.html` file in this folder directly in your browser.
- **Online:** Enable GitHub Pages (**Settings → Pages → Deploy from a branch**, `main`, `/ (root)`).

All dashboards support responsive layouts and automatic light/dark mode via `prefers-color-scheme: dark`.

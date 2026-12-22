# Data Analytics Dashboards

A portfolio of **six end-to-end data analytics projects** combining **Python**, **SQL**, **Excel**, and self-contained, story-driven dashboards—each built to turn raw data into clear business decisions.

Each dashboard follows the same **6-part storytelling framework**:

1. **Introduction** — Dataset scope and headline KPIs
2. **The Business Problem** — Why surface numbers aren't enough
3. **The Dashboard's Goal** — Decisions the analysis is designed to support
4. **Key Visuals** — Focused charts that each answer a single question
5. **Insights** — Concrete findings backed by exact figures
6. **Business Impact** — Actionable priorities and illustrative estimates

Browse all six projects from [index.html](index.html).

---

## Project Summary

### End-to-End Projects (Kaggle Datasets · Code, SQL & Excel Included)

| Project | Stack | Dataset Scope | Key Finding | Links |
|---|---|---|---|---|
| **Telco Customer Churn** | Python · SQL (SQLite) | 7,043 subscribers | Month-to-month contracts drive **86.9%** of $139.1K lost MRR; Fiber + no Tech Support churns at **49.4%** | [Dashboard](dashboards/telco_churn_dashboard.html) · [Code & SQL](projects/01_telco_churn_python_sql/) |
| **Netflix Catalog Strategy** | Python · SQL (SQLite) | 7,787 titles (117 countries) | Peak additions in 2019 (2,153); TV share climbed to **34.7%** in 2020; **45.3%** mature ratings | [Dashboard](dashboards/netflix_catalog_dashboard.html) · [Code & SQL](projects/02_netflix_catalog_python_sql/) |
| **Superstore Sales & Profit** | Excel · SQL (SQLite) | 9,994 order lines ($2.30M sales) | Discounts >20% wiped out **$135.4K** in profit; zero-discount orders earn **29.5%** margin | [Dashboard](dashboards/superstore_excel_sql_dashboard.html) · [Excel (.xlsx)](projects/03_superstore_excel_sql/superstore_dashboard.xlsx) · [SQL](projects/03_superstore_excel_sql/queries.sql) |

### Exploratory Story Dashboards

| Project | Dataset Scope | Key Finding | Dashboard |
|---|---|---|---|
| **Retail Sales 2023** | 1,000 transactions (Beauty, Clothing, Electronics) | Premium items are ~40% of sales but **88.4%** of revenue; 4-item baskets drive **41%** of sales | [Dashboard](dashboards/retail_dashboard.html) · [README](projects/04_retail_sales_2023/README.md) |
| **Medical Insurance Cost Analysis** | 1,338 insured records, 7 features | Smokers are 20.5% of people but **49.5%** of total charges (~3.8× non-smokers) | [Dashboard](dashboards/insurance_dashboard.html) · [README](projects/05_medical_insurance_costs/README.md) |
| **India Air Quality (1987–2015)** | 435,742 readings across 304 locations | SO2 fell **68%** (1995–2015), while PM10 stays ~**1.7×** India's annual limit of 60 µg/m³ | [Dashboard](dashboards/air_quality_dashboard.html) · [README](projects/06_india_air_quality/README.md) |

---

## Repository Structure

```text
.
├── .gitignore
├── index.html                                    # Portfolio hub linking all 6 dashboards
├── README.md                                     # Portfolio overview (this file)
├── dashboards/
│   ├── README.md                                 # Guide to all 6 HTML dashboards
│   ├── telco_churn_dashboard.html                # Python + SQL (Kaggle)
│   ├── netflix_catalog_dashboard.html            # Python + SQL (Kaggle)
│   ├── superstore_excel_sql_dashboard.html       # Excel + SQL (Kaggle)
│   ├── retail_dashboard.html                     # Story dashboard
│   ├── insurance_dashboard.html                  # Story dashboard
│   └── air_quality_dashboard.html                # Story dashboard
└── projects/
    ├── 01_telco_churn_python_sql/
    │   ├── analysis.py                           # Python + SQLite ETL & query runner
    │   ├── schema.sql                            # Normalized 3-table schema
    │   ├── queries.sql                           # 8 analytical SQL queries (CTEs, RANK)
    │   ├── summary.json                          # Verified SQL outputs
    │   └── README.md
    ├── 02_netflix_catalog_python_sql/
    │   ├── analysis.py                           # Python + SQLite ETL & bridge-table builder
    │   ├── schema.sql                            # Normalized schema (titles, genres, countries)
    │   ├── queries.sql                           # 9 analytical SQL queries (JOINs, LAG YoY)
    │   ├── summary.json                          # Verified SQL outputs
    │   └── README.md
    ├── 03_superstore_excel_sql/
    │   ├── build_excel_and_sql.py                # Builds SQLite DB + Excel dashboard workbook
    │   ├── schema.sql                            # Normalized schema (customers, products, order_items)
    │   ├── queries.sql                           # 9 analytical SQL queries (margins, discounts, YoY)
    │   ├── superstore_dashboard.xlsx             # Live Excel workbook (formulas, charts, Pivot-ready)
    │   ├── summary.json                          # Verified SQL outputs
    │   └── README.md
    ├── 04_retail_sales_2023/
    │   └── README.md
    ├── 05_medical_insurance_costs/
    │   └── README.md
    └── 06_india_air_quality/
        └── README.md
```

---

## End-to-End Projects (Kaggle)

### 1. Telco Customer Churn — Python + SQL
[`dashboards/telco_churn_dashboard.html`](dashboards/telco_churn_dashboard.html) · [`projects/01_telco_churn_python_sql/`](projects/01_telco_churn_python_sql/)

- **Kaggle Source:** `blastchar/telco-customer-churn` (IBM Telco Customer Churn; 7,043 subscribers)
- **Data Engineering & SQL:** Normalized into `customers`, `services`, and `billing` tables in SQLite. `queries.sql` uses `JOIN`s, CTEs, `CASE` bucketing, and `RANK() OVER` window functions.
- **Key Findings:**
  - **26.5% overall churn** (1,869 customers), costing **$139.1K in MRR** (30.5% of $456.1K total MRR).
  - **Month-to-month contracts:** 42.7% churn, generating **86.9%** of all lost MRR ($120.8K), vs. 2.8% for two-year contracts.
  - **Early tenure risk:** 0–6 month customers churn at **52.9%** vs. 9.5% at 49–72 months.
  - **Service gap:** Fiber optic without Tech Support churns at **49.4%** (1,101 lost) vs. **22.6%** with Tech Support.
  - **#1 risk segment:** Month-to-month + Fiber optic + 0–12 mo tenure → **70.2% churn**, **$53.2K/mo lost MRR**.

### 2. Netflix Movies & TV Shows Catalog — Python + SQL
[`dashboards/netflix_catalog_dashboard.html`](dashboards/netflix_catalog_dashboard.html) · [`projects/02_netflix_catalog_python_sql/`](projects/02_netflix_catalog_python_sql/)

- **Kaggle Source:** `shivamb/netflix-shows` (7,787 titles; TidyTuesday snapshot)
- **Data Engineering & SQL:** Parses dates/durations and unnests comma-separated genres and countries into bridge tables (`title_genres`: 17,071 links; `title_countries`: 9,063 links). Uses `LAG()` window functions for YoY growth.
- **Key Findings:**
  - **69.1% Movies** (5,377) and **30.9% TV Shows** (2,410) across **117 countries** and **42 genres**.
  - **Format shift:** Additions peaked in 2019 (2,153) and eased -6.7% in 2020 (2,009), while **TV share rose from 25.5% (2018) to 34.7% (2020)**.
  - **Regional specialization:** US (3,297), India (990, **92.4% movies**), UK (723), vs. South Korea (212, **74.1% TV**) and Japan (287, **64.1% TV**).
  - **Rating & freshness:** **45.3% Mature** (TV-MA/R/NC-17) vs. 10.1% Kids & Family; **36.4%** added the same year as release.
  - **Short-run TV:** **66.7%** of TV shows have just 1 season; **49.6%** of movies run 90–119 minutes.

### 3. Sample Superstore Sales & Profit — Excel + SQL
[`dashboards/superstore_excel_sql_dashboard.html`](dashboards/superstore_excel_sql_dashboard.html) · [`superstore_dashboard.xlsx`](projects/03_superstore_excel_sql/superstore_dashboard.xlsx) · [`projects/03_superstore_excel_sql/`](projects/03_superstore_excel_sql/)

- **Kaggle Source:** `vivek468/superstore-dataset-final` (9,994 line items across 5,009 orders, 2015–2018)
- **Excel Deliverable (`superstore_dashboard.xlsx`):** 4 formatted sheets — **`Dashboard`** (live `SUMIFS`/`COUNTIFS`/`AVERAGEIFS` KPIs, conditional formatting, 3 native Excel charts), **`SQL_Results`** (outputs of all SQL queries), **`Pivot_Ready`** (Year × Region × Category × Segment), and **`Clean_Data`** (9,994 filtered rows).
- **Key Findings (verified identically in SQLite & Excel formulas):**
  - **$2.30M sales**, **$286.4K profit** (**12.5% margin**), 5,009 orders, 793 customers.
  - **Discount erosion:** 0% discount earns **$321.0K** (29.5% margin) and 1–20% earns **$100.8K** (11.9%), while 21–40% loses **-$35.8K** (-15.3%) and 41%+ loses **-$99.6K** (-77.4%)—**$135.4K destroyed**.
  - **Product drains:** Tables (-$17.7K), Bookcases (-$3.5K), and Supplies (-$1.2K) lose money; Copiers (+$55.6K, 37.2% margin) lead.
  - **Loss-making states:** Texas (-$25.7K, 37.0% avg discount), Ohio (-$17.0K), Pennsylvania (-$15.6K), and Illinois (-$12.6K, 39.0% avg discount).

---

## Exploratory Story Dashboards

### 4. Retail Sales 2023: Where the Money Really Comes From
[`dashboards/retail_dashboard.html`](dashboards/retail_dashboard.html) · [`projects/04_retail_sales_2023/README.md`](projects/04_retail_sales_2023/README.md)
- 1,000 synthetic transactions ($456K revenue, $456 AOV). Premium items (~40% of transactions) generate **88.4%** of revenue ($403K). 4-item baskets drive 41% ($186K). May ($53K) and Saturday ($79K) peak.

### 5. Medical Insurance Costs: What Really Drives the Bill
[`dashboards/insurance_dashboard.html`](dashboards/insurance_dashboard.html) · [`projects/05_medical_insurance_costs/README.md`](projects/05_medical_insurance_costs/README.md)
- 1,338 records ($17.8M total charges, $13.3K mean vs. $9.4K median). Smokers are **20.5%** of people but **49.5%** of charges ($32.1K vs. $8.4K avg); obese smokers average **$41.7K**.

### 6. India Air Quality (1987–2015): Cleaner Gases, Stubborn Dust
[`dashboards/air_quality_dashboard.html`](dashboards/air_quality_dashboard.html) · [`projects/06_india_air_quality/README.md`](projects/06_india_air_quality/README.md)
- 435,742 readings across 304 monitoring locations. SO2 fell **68%** (26.0 → 8.4 µg/m³), NO2 stayed flat (23.6 µg/m³ in 2015), and PM10 remains **100.9 µg/m³** (~1.7× India's annual limit of 60).

---

## How to View & Run

- **View online:** Enable GitHub Pages (**Settings → Pages → Deploy from a branch**, `main`, `/ (root)`) to browse all 6 dashboards and download the `.xlsx` workbook.
- **View locally:** Clone this repo and open `index.html` or any file in `dashboards/` directly in your browser.
- **Re-run Python/SQL/Excel pipelines:** Install `pandas` and `openpyxl`, place the respective Kaggle CSV files in `data/` (excluded via `.gitignore`), and run the script inside each folder under `projects/`.

---

## Notes & Disclaimer

- Raw CSV datasets and generated `.db` SQLite files are excluded via `.gitignore` to keep the repository lightweight.
- Datasets were sourced from classic Kaggle datasets (`blastchar/telco-customer-churn`, `shivamb/netflix-shows`, `vivek468/superstore-dataset-final`).
- Practice/simulated datasets illustrate analytical patterns rather than real-world company financials or causal claims. All business impact figures are illustrative estimates.

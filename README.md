# Data Analytics Dashboards

A portfolio of three self-contained, story-driven data analytics dashboards built to answer one clear question per project—turning raw datasets into concise executive narratives.

Each dashboard follows the same **6-part storytelling framework**:

1. **Introduction** — Dataset scope and headline KPIs
2. **The Business Problem** — Why the surface numbers aren't enough
3. **The Dashboard's Goal** — What decisions the view is designed to support
4. **Key Visuals** — Focused charts that each answer a single question
5. **Insights** — Concrete findings backed by exact figures
6. **Business Impact** — Actionable priorities and illustrative estimates

**Tools:** Python (Pandas) for cleaning and analysis · HTML, CSS, and vanilla JavaScript (inline SVG charts) for presentation

---

## Project Summary

| Project | Dataset Scope | Key Finding | Dashboard |
|---|---|---|---|
| **Retail Sales 2023** | 1,000 transactions (Beauty, Clothing, Electronics) | Premium items are ~40% of transactions but **88.4%** of revenue; 4-item baskets drive **41%** of sales | [View dashboard](dashboards/retail_dashboard.html) |
| **Medical Insurance Cost Analysis** | 1,338 insured records, 7 features | Smokers are 20.5% of people but **49.5%** of total charges (~3.8× non-smokers) | [View dashboard](dashboards/insurance_dashboard.html) |
| **India Air Quality (1987–2015)** | 435,742 readings across 304 locations (34 states/UTs) | SO2 fell **68%** (1995–2015), while PM10 stays ~**1.7×** India's annual limit of 60 µg/m³ | [View dashboard](dashboards/air_quality_dashboard.html) |

Browse all three from the landing page: [index.html](index.html).

---

## Repository Structure

```text
.
├── .gitignore
├── index.html                               # Landing page linking all dashboards
├── README.md
└── dashboards/
    ├── retail_dashboard.html                # Retail Sales 2023 story dashboard
    ├── insurance_dashboard.html             # Medical Insurance Costs story dashboard
    └── air_quality_dashboard.html           # India Air Quality (1987–2015) story dashboard
```

---

## Projects

### 1. Retail Sales 2023: Where the Money Really Comes From
[`dashboards/retail_dashboard.html`](dashboards/retail_dashboard.html)

- **Dataset:** 1,000 synthetic transactions (1 Jan 2023 – 1 Jan 2024) from 1,000 unique customers across Beauty, Clothing, and Electronics. Columns: `Transaction ID`, `Date`, `Customer ID`, `Gender`, `Age`, `Product Category`, `Quantity`, `Price per Unit`, and `Total Amount`.
- **Headline KPIs:** $456K total revenue · 1,000 transactions · $456 average order value · 1,000 unique customers.
- **Business Problem:** Categories, genders, and age groups look evenly balanced on the surface—hiding 2×+ monthly revenue swings, heavy dependence on high-priced items, and zero repeat purchases.
- **Visuals:** Monthly revenue bar chart (2023), transaction vs. revenue share by price tier, revenue by basket size (1–4 items), age × category revenue heatmap, and revenue by day of week.
- **Key Insights:**
  - **Premium concentration:** 396 transactions priced at 300 or 500 (~40%) generate $403K (**88.4%** of revenue); the remaining 604 low-priced items (25–50) generate just $53K (11.6%).
  - **Price drives order value, not demographics:** Price per unit correlates strongly with order value (`0.85`), while age does not (`-0.06`). Men and women spend similarly, and every category sells across all price tiers.
  - **Bigger baskets multiply revenue:** 4-item orders bring in $186K (41% of revenue) vs. $45K for 1-item orders, $81K for 2-item, and $144K for 3-item orders.
  - **No repeat customers:** All 1,000 transactions belong to distinct customer IDs (likely by synthetic design, though retention would be the first metric to track in a real store).
  - **Seasonality & timing:** Q2 ($124K) and Q4 ($126K) lead; Q3 ($96K) trails. May ($53K) and October ($47K) peak; September ($24K) and March ($29K) dip. Saturday is the strongest day ($79K), nearly 50% above Thursday ($54K).
  - **Age-group preferences:** Ages 25–34 lead in Clothing ($42K), 55+ in Electronics ($38K), and 45–54 in Beauty ($36K); ages 18–24 spend the least overall ($75K).
- **Illustrative Business Impact:**
  - Upgrading 60 of the 604 low-priced buyers to a premium item: **+$56K** (~12% revenue lift).
  - Winning back 1 in 10 customers for one average order: **+$46K** (~10% revenue lift).
  - Targeted campaigns for September, March, and weekends to smooth demand.
- **Notes:** Synthetic dataset; `$` is used for readability (no currency is specified in the source file). The single transaction on 1 Jan 2024 is excluded from the monthly chart.

---

### 2. Medical Insurance Costs: What Really Drives the Bill
[`dashboards/insurance_dashboard.html`](dashboards/insurance_dashboard.html)

- **Dataset:** 1,338 insured individuals with 7 attributes and no missing values.
- **Headline KPIs:** $17.8M total charges · 1,338 people insured · $13.3K average charge · $9.4K median charge.
- **Business Problem:** Because the average ($13.3K) is well above the median ($9.4K), a small group of high-cost individuals pulls total claims upward. Pricing fairly requires separating real cost drivers from weak signals.
- **Visuals:** Share of people vs. total charges (smokers vs. non-smokers), average charge by age group (grouped by smoking status), average charge by BMI category (grouped by smoking status), and average charge by sex and region.
- **Key Insights:**
  - **Smoking is the dominant driver:** Smokers represent **20.5%** of people but **49.5%** of total charges, averaging $32.1K vs. $8.4K for non-smokers (~3.8× higher).
  - **Extreme-cost concentration:** **98%** of people in the top 10% of charges are smokers.
  - **Age raises costs steadily:** Average charges climb from $9.2K (ages 18–29) to $17.9K (ages 50–64). Non-smoker averages roughly triple ($4.4K → $13.4K), while smokers rise from $27.5K to $38.7K.
  - **Obesity amplifies smoking risk:** Obese smokers average $41.7K (~2× non-obese smokers at $21.4K). Among non-smokers, the gap is small ($8.9K obese vs. $7.7K normal weight).
  - **Sex, region, and children barely move the needle:** Regional averages sit between $12.3K (Southwest) and $14.7K (Southeast); men average $14.0K vs. $12.6K for women.
- **Illustrative Business Impact:**
  - The 145 people who are both smokers and obese account for **34%** of all charges.
  - If 10% of smokers (~27 people) quit, the gap to non-smoker averages implies savings of up to **~$640K** (~4% of total charges; actual realized savings would be smaller).
  - Prioritizing smoking status and age over sex or region yields fairer, risk-aligned pricing.
- **Notes:** Practice dataset; `$` is used for readability (no currency is specified in the source file). Group averages reflect associations in the data, not causal proof.

---

### 3. India Air Quality (1987–2015): Cleaner Gases, Stubborn Dust
[`dashboards/air_quality_dashboard.html`](dashboards/air_quality_dashboard.html)

- **Dataset:** 435,742 pollution readings across 304 monitoring locations in 34 states and territories over 29 years (1987–2015), tracking sulphur dioxide (**SO2**), nitrogen dioxide (**NO2**), and fine dust (**PM10**, listed as RSPM in the source file) in µg/m³.
- **Headline KPIs:** 435,742 readings · 304 locations · 29 years (1987–2015) · 3 tracked pollutants.
- **Business Problem:** Decades of uneven monitoring make it hard for regulators and city leaders to see which pollutants improved, which stayed dangerous, and where/when action is most urgent.
- **Visuals:** Yearly SO2 and NO2 line chart (1987–2015), yearly PM10 bar chart (2004–2015) with India's 60 µg/m³ annual limit line, top 8 most affected states by average PM10, and monthly PM10 seasonality (2010–2015).
- **Key Insights:**
  - **SO2 dropped sharply:** Fell **68%**, from 26.0 µg/m³ (1995) to 8.4 µg/m³ (2015).
  - **NO2 stayed flat:** 30.6 µg/m³ in 1987 vs. 23.6 in 2015, staying within a narrow ~22–29 band since 2000.
  - **PM10 remains stubbornly high:** Averaged 100.9 µg/m³ in 2015—about **1.7×** India's annual limit of 60 µg/m³—down slowly from 121.2 in 2004.
  - **Worst-affected states (PM10 avg):** Delhi (196.6), Uttar Pradesh (177.0), Punjab (173.5), Jharkhand (168.5), Haryana (149.9), Uttarakhand (149.0), Rajasthan (142.0), and Chhattisgarh (126.5). Delhi's NO2 is also high (53.5 µg/m³).
  - **Strong winter spike:** December PM10 averages 123.1 µg/m³ vs. 86.9 in August—about **40%** higher than monsoon months.
- **Policy & Planning Impact:**
  - **41%** cut needed in national average PM10 (100.9 → 60 µg/m³).
  - **70%** cut needed in Delhi (196.6 → 60 µg/m³).
  - Focus resources on fine dust and NO2 (traffic and combustion), prioritize Delhi, Uttar Pradesh, and Punjab, and intensify dust controls during winter.
- **Notes & Caveats:** The monitoring network expanded from ~300 readings/year (1987) to nearly 49,000/year (2015), so long-term trends partly reflect where stations were added. PM10 has been recorded since 2003 (chart displays 2004–2015). PM2.5 is excluded because ~98% of values are missing. Records without valid dates were dropped. Annual limit values are commonly cited national standards—verify current official figures for compliance.

---

## How to View the Dashboards

### Locally
1. Clone or download this repository:
   ```bash
   git clone https://github.com/dangiastha005-commits/My-Dashboards---Data-Analyst.git
   ```
2. Open `index.html` or any file in `dashboards/` directly in your browser. No build step, server, or external library installation is required.

### Online (GitHub Pages)
1. Open the repository on GitHub and go to **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch `main` and folder `/ (root)`, then click **Save**.
4. Open the generated GitHub Pages URL once deployment completes.

---

## Design & Technical Highlights

- **Zero-dependency charts:** Pure HTML, CSS, and vanilla JavaScript with crisp, inline SVG graphics.
- **Adaptive theme:** Automatically follows the viewer's light/dark mode preference (`prefers-color-scheme: dark`).
- **Responsive layout:** Readable on both desktop and mobile screens with horizontal scroll containers for charts and tables.
- **Data hygiene:** Raw datasets (`.csv`, `.zip`, `data/`) are excluded via `.gitignore` for size and licensing reasons; findings are presented from cleaned, aggregated summaries.

---

## Disclaimer

- The retail and insurance datasets are simulated or public practice datasets; insights describe patterns within those datasets, not real businesses or underwriting advice.
- All business impact figures are illustrative estimates based on historical averages, not forecasts.
- Raw data files and cleaning scripts are not included in this repository.

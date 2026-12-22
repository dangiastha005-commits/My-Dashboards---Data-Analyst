# Medical Insurance Costs: What Really Drives the Bill

- **Type:** Exploratory story dashboard
- **Stack:** Python (Pandas) for cleaning & analysis · HTML, CSS & vanilla JavaScript (inline SVG charts)
- **Dashboard:** [`../../dashboards/insurance_dashboard.html`](../../dashboards/insurance_dashboard.html)

## Dataset Scope
- **1,338 insured records**, 7 features, **0 missing values**.
- Key factors evaluated: smoking status, age, body mass index (BMI), sex, region, and number of children.

## Business Problem
The average charge ($13.3K) is far above the median ($9.4K), meaning a small group of high-cost individuals pulls claims upward. Without identifying the true cost drivers, pricing either overcharges low-risk customers or under-collects on the costliest group.

## Dashboard Goal
Separate factors that strongly move medical insurance charges (smoking, age, BMI interaction) from those that barely matter (sex, region, children), guiding fairer pricing and wellness investments.

## Key Visuals
1. **Share of people vs. total charges** — Smokers vs. non-smokers
2. **Average charge by age group** — Grouped by smoking status (18–29, 30–39, 40–49, 50–64)
3. **Average charge by BMI category** — Grouped by smoking status (Under 18.5, Normal, Overweight, Obese)
4. **Average charge by sex and region** — Comparing minor cost drivers

## Key Insights
- **Headline KPIs:** $17.8M total charges · 1,338 people insured · $13.3K average charge · $9.4K median charge.
- **Smoking is the dominant driver:** Smokers are **20.5%** of people but **49.5%** of charges, averaging **$32.1K** vs. **$8.4K** for non-smokers (~3.8× higher).
- **Extreme-cost concentration:** **98%** of people in the top 10% of charges are smokers.
- **Steady age progression:** Average charges grow from $9.2K (18–29) to $17.9K (50–64); non-smokers roughly triple ($4.4K → $13.4K), while smokers rise from $27.5K to $38.7K.
- **Obesity amplifies smoking cost:** Obese smokers average **$41.7K** (~2× non-obese smokers at $21.4K). Among non-smokers, obesity adds little ($8.9K vs. $7.7K normal weight).
- **Weak factors:** Regions range tightly from $12.3K (Southwest) to $14.7K (Southeast); men average $14.0K vs. $12.6K for women.

## Business Impact (Illustrative)
- The **145 obese smokers** account for **34% of all charges**.
- If **10% of smokers (~27 people)** quit, the non-smoker average gap implies savings up to **~$640K (~4% of total charges; actual savings would be lower)**.
- Pricing and screening focused on smoking status and age rather than sex or region better align with actual claims risk.

## Notes
- Public/practice dataset; `$` is displayed for readability (currency is not specified in the raw file).
- Group averages describe observational patterns in the data, not causal proof or real underwriting guidance.
- Raw CSV data and analysis notebook/script are not stored in this repository.

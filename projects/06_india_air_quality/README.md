# India Air Quality (1987–2015): Cleaner Gases, Stubborn Dust

- **Type:** Exploratory story dashboard
- **Stack:** Python (Pandas) for cleaning & analysis · HTML, CSS & vanilla JavaScript (inline SVG charts)
- **Dashboard:** [`../../dashboards/air_quality_dashboard.html`](../../dashboards/air_quality_dashboard.html)

## Dataset Scope
- **435,742 pollution readings** from **304 monitoring locations** across **34 states and territories** over **29 years (1987–2015)**.
- Pollutants tracked (in µg/m³): sulphur dioxide (**SO2**), nitrogen dioxide (**NO2**), and fine dust (**PM10**, labeled RSPM in the source file).

## Business Problem
Almost three decades of uneven monitoring data make it difficult to tell what has genuinely improved, what remains dangerously high, and where and when interventions matter most.

## Dashboard Goal
Condense hundreds of thousands of readings into one clear policy story highlighting which pollutant demands priority action, which states are hardest hit, and which season spikes highest.

## Key Visuals
1. **Yearly SO2 and NO2 line chart (1987–2015)** — Gaseous pollutant trends over time
2. **Yearly PM10 bar chart (2004–2015)** — Compared against India's 60 µg/m³ annual limit line
3. **Top 8 most affected states (PM10)** — Compared against the 60 µg/m³ limit
4. **Monthly PM10 seasonality (2010–2015)** — Winter vs. monsoon contrast

## Key Insights
- **Headline KPIs:** 435,742 readings · 304 locations · 29 years (1987–2015) · 3 pollutants tracked.
- **SO2 dropped sharply:** Average fell **68%**, from **26.0 µg/m³ (1995)** to **8.4 µg/m³ (2015)**.
- **NO2 barely moved:** 30.6 µg/m³ in 1987 vs. 23.6 in 2015; flat inside a ~22–29 band since 2000.
- **PM10 stays well above the limit:** Averaged **100.9 µg/m³ in 2015** (~1.7× India's annual limit of 60 µg/m³), easing slowly from 121.2 in 2004.
- **Most affected states (avg PM10):** Delhi (**196.6**), Uttar Pradesh (**177.0**), Punjab (**173.5**), Jharkhand (168.5), Haryana (149.9), Uttarakhand (149.0), Rajasthan (142.0), and Chhattisgarh (126.5). Delhi's NO2 is also high (**53.5 µg/m³**).
- **Winter air is ~40% dirtier than monsoon:** December averages **123.1 µg/m³** vs. **86.9 µg/m³** in August.

## Policy & Planning Impact
- **41% reduction needed** in national average PM10 (100.9 → 60 µg/m³).
- **70% reduction needed** in Delhi (196.6 → 60 µg/m³).
- Preserve SO2 gains, redirect effort toward fine dust and NO2 (traffic/combustion), prioritize Delhi, Uttar Pradesh, and Punjab, and intensify winter dust controls.

## Notes & Caveats
- The monitoring network grew from ~300 readings/year (1987) to nearly 49,000/year (2015), so long-term trends partly reflect expanding station coverage.
- PM10 has been recorded since 2003 (the yearly chart displays 2004–2015); **PM2.5 is excluded** because ~98% of values are missing.
- Records with invalid dates were dropped. Annual limits reflect commonly cited standards—verify current official figures before compliance use.
- Raw CSV data and analysis notebook/script are not stored in this repository.

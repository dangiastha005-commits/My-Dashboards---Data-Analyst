# Data Analytics Dashboards

Three story-driven dashboards, each following the same structure: Introduction, Business Problem, Dashboard's Goal, Key Visuals, Insights, Business Impact.

**Tools:** Python (Pandas) for cleaning and analysis; HTML, CSS and JavaScript for the dashboards.

| Project | Data | Key finding |
|---|---|---|
| [Retail Sales Performance](dashboards/retail_dashboard.html) | 1,000 transactions | Premium items are 40% of sales but 88% of revenue; 4-item baskets earn 41% of sales |
| [Medical Insurance Cost Analysis](dashboards/insurance_dashboard.html) | 1,338 records | Smokers are 20% of customers but 49% of total charges (about 3.8x the average of non-smokers) |
| [India Air Quality 1987-2015](dashboards/air_quality_dashboard.html) | 435,742 readings, 304 locations | SO2 fell 68% from 1995 to 2015, while PM10 remains about 1.7x India's annual limit |

## View the dashboards
- **Locally:** download the repo and open any file in `dashboards/` in your browser.
- **Online:** enable GitHub Pages (Settings > Pages > Deploy from branch `main`, folder `/root`) and open the generated link.

## Notes
- The retail and insurance datasets are simulated or public practice datasets; findings describe patterns in that data, not real businesses.
- Air quality trends partly reflect the monitoring network growing from about 300 readings a year (1987) to about 49,000 (2015). PM2.5 is excluded because about 98% of it is missing.
- Raw data files are not included in this repository.

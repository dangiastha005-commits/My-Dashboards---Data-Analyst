# Netflix Movies & TV Shows Catalog Analysis (Python + SQL)

- **Source (Kaggle):** `shivamb/netflix-shows` (7,787 titles; snapshot via TidyTuesday)
- **Stack:** Python (`pandas`, `sqlite3`) · SQL (relational bridge JOINs, CTEs, `LAG() OVER`) · HTML/SVG Dashboard
- **Dashboard:** [`../../dashboards/netflix_catalog_dashboard.html`](../../dashboards/netflix_catalog_dashboard.html)

## Files
- `schema.sql` — Normalized SQLite schema (`titles`, `title_genres`, `title_countries`)
- `queries.sql` — 9 analytical SQL queries (YoY growth via `LAG()`, top countries/genres, rating tiers, freshness, runtimes)
- `analysis.py` — Parses durations/dates, unnests comma-separated genres and countries into bridge tables, builds SQLite DB, exports `summary.json`
- `summary.json` — Verified query outputs used to build the dashboard

## Key Results
- **7,787 titles:** 5,377 Movies (69.1%) and 2,410 TV Shows (30.9%) across **117 countries** and **42 genres**
- **17,071 genre links** and **9,063 country links** created via normalization
- **Peak additions in 2019** (2,153 titles); 2020 eased -6.7% overall, yet TV share jumped to **34.7%** (697 TV shows vs. 656 in 2019)
- **India** (990 titles, 92.4% movies) vs. **South Korea** (212 titles, **74.1% TV**) and **Japan** (287 titles, **64.1% TV**)
- **45.3% Mature** (TV-MA / R / NC-17) vs. 10.1% Kids & Family
- **Freshness:** 36.4% added in release year; **66.7%** of TV shows have 1 season

## Run Locally
Place the CSV at `../../data/netflix_titles.csv`, then run:
```bash
python analysis.py
```

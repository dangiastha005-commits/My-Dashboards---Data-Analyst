# Netflix Movies & TV Shows Catalog Analysis (Python + SQL)

- **Source (Kaggle):** `shivamb/netflix-shows` (7,787 titles; snapshot via TidyTuesday)
- **Stack:** Python (`pandas`, `sqlite3`) · SQL (bridge-table `JOIN`s, CTEs, `LAG() OVER`) · HTML/SVG Dashboard
- **Dashboard:** [`../../dashboards/netflix_catalog_dashboard.html`](../../dashboards/netflix_catalog_dashboard.html)

## Business Problem
Streaming catalogs store comma-separated genres and multi-country co-productions inside flat text columns, making accurate counts difficult without normalization. Content teams need clear answers on whether the library is shifting toward TV, which countries supply movies vs. series, how mature the rating mix is, and how fresh the catalog remains.

## Dashboard Goal
Unnest multi-value fields into normalized relational SQL tables (`titles`, `title_genres`, `title_countries`) and quantify catalog growth, YoY format shifts, regional strengths, rating tiers, and release lag.

## Data Engineering & Quality Notes
- Loaded **7,787 titles** (5,377 Movies, 2,410 TV Shows).
- Normalized multi-value columns into **17,071 genre links** (42 distinct genres) and **9,063 country links** (117 distinct countries across 7,280 titles with country data).
- Flagged **2,389 missing director** values (filled as `Unknown`) and **10 missing `date_added`** values.
- Parsed `duration` into numeric value + unit (minutes for Movies, seasons for TV Shows) and calculated `years_to_add = year_added - release_year`.

## Key Findings
- **Headline KPIs:** 7,787 titles · **69.1% Movies** (5,377) / **30.9% TV Shows** (2,410) · 117 countries · 42 genres · avg movie runtime 99.3 min · avg lag 4.6 years.
- **Growth & format shift (2015–2020):** Total additions peaked in **2019 (2,153 titles)** and dipped **-6.7%** in 2020 (2,009)—yet TV show additions *rose* from 656 to 697, pushing TV share from **25.5% (2018) to 34.7% (2020)**.
- **Country specialization:** United States leads (3,297 titles), followed by India (990, **92.4% movies**) and UK (723). **South Korea (74.1% TV)** and **Japan (64.1% TV)** act as series-focused hubs.
- **Top genres:** International Movies (2,437), Dramas (2,106), Comedies (1,471), International TV Shows (1,199), Documentaries (786), Action & Adventure (721), and TV Dramas (704).
- **Audience ratings:** **45.3% Mature** (TV-MA / R / NC-17), 29.8% Teens (TV-14 / PG-13), 13.5% Parental Guidance (TV-PG / PG), and **10.1% Kids & Family**.
- **Catalog freshness:** **36.4%** added in the same year as release; **27.4%** within 1–2 years (63.8% under 3 years old).
- **Length & seasons:** **49.6% of movies** run 90–119 min; **66.7% of TV shows (1,608)** have just 1 season.

## Business Impact
- **TV-first momentum:** Continuing series investment supports multi-episode viewer retention even when film volume plateaus.
- **Balanced regional sourcing:** Combining India's high-volume film pipeline with Korean and Japanese series hubs diversifies catalog depth.
- **Family-friendly opportunity:** At 10.1% of titles, Kids & Family programming is a clear whitespace lever.

## Files in This Folder
- `schema.sql` — Normalized SQLite schema (`titles`, `title_genres`, `title_countries`)
- `queries.sql` — 9 analytical SQL queries (YoY growth via `LAG()`, countries, genres, ratings, freshness, runtime, seasons, seasonality)
- `analysis.py` — Parsing, bridge-table normalization, SQLite build, query execution, and `summary.json` export
- `summary.json` — Verified query outputs powering the dashboard

## How to Run Locally
1. Place `netflix_titles.csv` at `../../data/netflix_titles.csv`.
2. Install `pandas` (`pip install pandas`) and run:
   ```bash
   python analysis.py
   ```

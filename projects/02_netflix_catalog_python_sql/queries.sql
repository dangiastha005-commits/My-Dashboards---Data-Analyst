-- Analytical SQL Queries: Netflix Movies & TV Shows Catalog
-- Demonstrates relational JOINs on bridge tables, CTEs, LAG() YoY growth, and ranking.

-- 1. Executive KPIs
-- name: kpis
SELECT
    COUNT(*)                                                AS total_titles,
    SUM(CASE WHEN type = 'Movie' THEN 1 ELSE 0 END)         AS movies,
    SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END)       AS tv_shows,
    ROUND(100.0 * SUM(CASE WHEN type = 'Movie' THEN 1 ELSE 0 END) / COUNT(*), 1) AS movie_pct,
    ROUND(100.0 * SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END) / COUNT(*), 1) AS tv_pct,
    (SELECT COUNT(DISTINCT country) FROM title_countries)   AS unique_countries,
    (SELECT COUNT(DISTINCT genre) FROM title_genres)        AS unique_genres,
    MIN(year_added)                                         AS min_year_added,
    MAX(year_added)                                         AS max_year_added,
    ROUND(AVG(CASE WHEN type = 'Movie' THEN duration_value END), 1) AS avg_movie_min,
    ROUND(AVG(CASE WHEN years_to_add >= 0 THEN years_to_add END), 1) AS avg_years_to_add
FROM titles;

-- 2. Titles Added by Year (with YoY growth via LAG window function)
-- name: added_by_year
WITH yearly AS (
    SELECT
        year_added,
        COUNT(*)                                            AS total_added,
        SUM(CASE WHEN type = 'Movie' THEN 1 ELSE 0 END)     AS movies,
        SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END)   AS tv_shows
    FROM titles
    WHERE year_added BETWEEN 2015 AND 2020
    GROUP BY year_added
)
SELECT
    year_added,
    total_added,
    movies,
    tv_shows,
    ROUND(100.0 * tv_shows / total_added, 1)                AS tv_share_pct,
    ROUND(100.0 * (total_added - LAG(total_added) OVER (ORDER BY year_added))
          / NULLIF(LAG(total_added) OVER (ORDER BY year_added), 0), 1) AS yoy_growth_pct
FROM yearly
ORDER BY year_added;

-- 3. Top 10 Countries by Title Count (JOIN bridge table)
-- name: top_countries
SELECT
    tc.country,
    COUNT(*)                                                AS total_titles,
    SUM(CASE WHEN t.type = 'Movie' THEN 1 ELSE 0 END)       AS movies,
    SUM(CASE WHEN t.type = 'TV Show' THEN 1 ELSE 0 END)     AS tv_shows,
    ROUND(100.0 * SUM(CASE WHEN t.type = 'TV Show' THEN 1 ELSE 0 END) / COUNT(*), 1) AS tv_share_pct
FROM title_countries tc
JOIN titles t ON tc.show_id = t.show_id
GROUP BY tc.country
ORDER BY total_titles DESC
LIMIT 10;

-- 4. Top 10 Genres by Title Count
-- name: top_genres
SELECT
    tg.genre,
    COUNT(*)                                                AS total_titles,
    SUM(CASE WHEN t.type = 'Movie' THEN 1 ELSE 0 END)       AS movies,
    SUM(CASE WHEN t.type = 'TV Show' THEN 1 ELSE 0 END)     AS tv_shows
FROM title_genres tg
JOIN titles t ON tg.show_id = t.show_id
GROUP BY tg.genre
ORDER BY total_titles DESC
LIMIT 10;

-- 5. Content Rating Breakdown (grouped into audience tiers)
-- name: by_rating
SELECT
    CASE
        WHEN rating IN ('TV-MA', 'R', 'NC-17') THEN 'Mature (TV-MA / R / NC-17)'
        WHEN rating IN ('TV-14', 'PG-13')      THEN 'Teens (TV-14 / PG-13)'
        WHEN rating IN ('TV-PG', 'PG')         THEN 'Parental Guidance (TV-PG / PG)'
        WHEN rating IN ('TV-Y', 'TV-Y7', 'TV-Y7-FV', 'TV-G', 'G') THEN 'Kids & Family'
        ELSE 'Other / Unrated'
    END                                                     AS audience_tier,
    COUNT(*)                                                AS total_titles,
    SUM(CASE WHEN type = 'Movie' THEN 1 ELSE 0 END)         AS movies,
    SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END)       AS tv_shows,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM titles), 1) AS share_pct
FROM titles
GROUP BY audience_tier
ORDER BY total_titles DESC;

-- 6. Catalog Freshness (Years between Release Year and Date Added)
-- name: freshness
SELECT
    CASE
        WHEN years_to_add <= 0  THEN 'Same year (Original/New)'
        WHEN years_to_add <= 2  THEN '1-2 years'
        WHEN years_to_add <= 5  THEN '3-5 years'
        WHEN years_to_add <= 10 THEN '6-10 years'
        ELSE '11+ years (Back catalog)'
    END                                                     AS lag_bucket,
    COUNT(*)                                                AS total_titles,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM titles WHERE years_to_add IS NOT NULL AND years_to_add >= 0), 1) AS share_pct
FROM titles
WHERE years_to_add IS NOT NULL AND years_to_add >= 0
GROUP BY lag_bucket
ORDER BY CASE lag_bucket
    WHEN 'Same year (Original/New)' THEN 1
    WHEN '1-2 years'                THEN 2
    WHEN '3-5 years'                THEN 3
    WHEN '6-10 years'               THEN 4
    ELSE 5
END;

-- 7. Movie Runtime Distribution
-- name: movie_runtime
SELECT
    CASE
        WHEN duration_value < 60   THEN '< 60 min'
        WHEN duration_value < 90   THEN '60-89 min'
        WHEN duration_value < 120  THEN '90-119 min'
        WHEN duration_value < 150  THEN '120-149 min'
        ELSE '150+ min'
    END                                                     AS runtime_band,
    COUNT(*)                                                AS movies,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM titles WHERE type = 'Movie' AND duration_value IS NOT NULL), 1) AS share_pct
FROM titles
WHERE type = 'Movie' AND duration_value IS NOT NULL
GROUP BY runtime_band
ORDER BY CASE runtime_band
    WHEN '< 60 min'    THEN 1
    WHEN '60-89 min'   THEN 2
    WHEN '90-119 min'  THEN 3
    WHEN '120-149 min' THEN 4
    ELSE 5
END;

-- 8. TV Show Season Distribution
-- name: tv_seasons
SELECT
    CASE
        WHEN duration_value = 1 THEN '1 Season'
        WHEN duration_value = 2 THEN '2 Seasons'
        WHEN duration_value = 3 THEN '3 Seasons'
        ELSE '4+ Seasons'
    END                                                     AS seasons_band,
    COUNT(*)                                                AS tv_shows,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM titles WHERE type = 'TV Show' AND duration_value IS NOT NULL), 1) AS share_pct
FROM titles
WHERE type = 'TV Show' AND duration_value IS NOT NULL
GROUP BY seasons_band
ORDER BY CASE seasons_band
    WHEN '1 Season'   THEN 1
    WHEN '2 Seasons'  THEN 2
    WHEN '3 Seasons'  THEN 3
    ELSE 4
END;

-- 9. Monthly Content Addition Seasonality
-- name: by_month
SELECT
    month_added,
    COUNT(*)                                                AS titles_added
FROM titles
WHERE month_added IS NOT NULL
GROUP BY month_added
ORDER BY month_added;

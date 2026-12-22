-- Normalized SQLite schema for Netflix Movies & TV Shows
-- Source (Kaggle): shivamb/netflix-shows

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS title_countries;
DROP TABLE IF EXISTS title_genres;
DROP TABLE IF EXISTS titles;

CREATE TABLE titles (
    show_id        TEXT PRIMARY KEY,
    type           TEXT NOT NULL CHECK (type IN ('Movie', 'TV Show')),
    title          TEXT NOT NULL,
    director       TEXT,
    date_added     TEXT,
    year_added     INTEGER,
    month_added    INTEGER,
    release_year   INTEGER,
    years_to_add   INTEGER,
    rating         TEXT,
    duration_value INTEGER,
    duration_unit  TEXT
);

CREATE TABLE title_genres (
    show_id TEXT NOT NULL,
    genre   TEXT NOT NULL,
    PRIMARY KEY (show_id, genre),
    FOREIGN KEY (show_id) REFERENCES titles (show_id)
);

CREATE TABLE title_countries (
    show_id TEXT NOT NULL,
    country TEXT NOT NULL,
    PRIMARY KEY (show_id, country),
    FOREIGN KEY (show_id) REFERENCES titles (show_id)
);

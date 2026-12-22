"""Netflix Movies & TV Shows Catalog Analysis (Python + SQLite).

Source (Kaggle): shivamb/netflix-shows
Expected local file: ../../data/netflix_titles.csv
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT.parent.parent / "data" / "netflix_titles.csv"
DB_PATH = ROOT / "netflix_catalog.db"
SCHEMA_PATH = ROOT / "schema.sql"
QUERIES_PATH = ROOT / "queries.sql"
OUTPUT_JSON = ROOT / "summary.json"


def parse_named_queries(sql_text: str) -> dict[str, str]:
    pattern = re.compile(r"--\s*name:\s*(\w+)\s*\n(.*?)(?=(?:--\s*\d+\.|--\s*name:|\Z))", re.S)
    return {m.group(1): m.group(2).strip().rstrip(";") for m in pattern.finditer(sql_text)}


def parse_duration(val: object) -> tuple[int | None, str | None]:
    if pd.isna(val):
        return None, None
    m = re.match(r"(\d+)\s+([A-Za-z]+)", str(val).strip())
    if not m:
        return None, None
    return int(m.group(1)), m.group(2)


def load_and_clean(csv_path: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    df = pd.read_csv(csv_path, encoding="utf-8")
    df["date_added_dt"] = pd.to_datetime(df["date_added"].astype(str).str.strip(), errors="coerce")
    df["year_added"] = df["date_added_dt"].dt.year.astype("Int64")
    df["month_added"] = df["date_added_dt"].dt.month.astype("Int64")
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")
    df["years_to_add"] = (df["year_added"] - df["release_year"]).astype("Int64")

    parsed = df["duration"].apply(parse_duration)
    df["duration_value"] = parsed.apply(lambda t: t[0]).astype("Int64")
    df["duration_unit"] = parsed.apply(lambda t: t[1])

    titles = df[[
        "show_id", "type", "title", "director", "date_added",
        "year_added", "month_added", "release_year", "years_to_add",
        "rating", "duration_value", "duration_unit",
    ]].copy()
    titles["director"] = titles["director"].fillna("Unknown")
    titles["rating"] = titles["rating"].fillna("Unrated")
    titles["date_added"] = df["date_added_dt"].dt.strftime("%Y-%m-%d")

    genre_rows = []
    country_rows = []
    for _, row in df[["show_id", "listed_in", "country"]].iterrows():
        sid = row["show_id"]
        if pd.notna(row["listed_in"]):
            seen = set()
            for g in str(row["listed_in"]).split(","):
                g_clean = g.strip()
                if g_clean and g_clean not in seen:
                    seen.add(g_clean)
                    genre_rows.append((sid, g_clean))
        if pd.notna(row["country"]):
            seen = set()
            for c in str(row["country"]).split(","):
                c_clean = c.strip()
                if c_clean and c_clean not in seen:
                    seen.add(c_clean)
                    country_rows.append((sid, c_clean))

    genres_df = pd.DataFrame(genre_rows, columns=["show_id", "genre"])
    countries_df = pd.DataFrame(country_rows, columns=["show_id", "country"])
    return titles, genres_df, countries_df


def build_sqlite(
    titles: pd.DataFrame, genres: pd.DataFrame, countries: pd.DataFrame, db_path: Path
) -> sqlite3.Connection:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    titles.to_sql("titles", conn, if_exists="append", index=False)
    genres.to_sql("title_genres", conn, if_exists="append", index=False)
    countries.to_sql("title_countries", conn, if_exists="append", index=False)
    conn.commit()
    return conn


def run_queries(conn: sqlite3.Connection) -> dict:
    queries = parse_named_queries(QUERIES_PATH.read_text(encoding="utf-8"))
    results: dict = {}
    for name, sql in queries.items():
        qdf = pd.read_sql_query(sql, conn)
        results[name] = qdf.to_dict(orient="records")
        print(f"\n=== {name} ===")
        print(qdf.to_string(index=False))
    return results


def main() -> None:
    titles, genres, countries = load_and_clean(DATA_PATH)
    conn = build_sqlite(titles, genres, countries, DB_PATH)
    try:
        results = run_queries(conn)
    finally:
        conn.close()

    results["data_quality"] = {
        "total_titles": int(len(titles)),
        "missing_director": int((titles["director"] == "Unknown").sum()),
        "missing_date_added": int(titles["year_added"].isna().sum()),
        "titles_with_country": int(countries["show_id"].nunique()),
        "genre_links": int(len(genres)),
        "country_links": int(len(countries)),
    }
    OUTPUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved verified SQL results to {OUTPUT_JSON}")


if __name__ == "__main__":
    main()

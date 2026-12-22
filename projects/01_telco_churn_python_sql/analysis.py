"""Telco Customer Churn Analysis (Python + SQLite).

Source (Kaggle): blastchar/telco-customer-churn
Expected local file: ../../data/telco_churn.csv
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT.parent.parent / "data" / "telco_churn.csv"
DB_PATH = ROOT / "telco_churn.db"
SCHEMA_PATH = ROOT / "schema.sql"
QUERIES_PATH = ROOT / "queries.sql"
OUTPUT_JSON = ROOT / "summary.json"

ADDON_COLS = ["OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport"]


def tenure_band(months: int) -> str:
    if months <= 6:
        return "0-6 mo"
    if months <= 12:
        return "7-12 mo"
    if months <= 24:
        return "13-24 mo"
    if months <= 48:
        return "25-48 mo"
    return "49-72 mo"


def parse_named_queries(sql_text: str) -> dict[str, str]:
    pattern = re.compile(r"--\s*name:\s*(\w+)\s*\n(.*?)(?=(?:--\s*\d+\.|--\s*name:|\Z))", re.S)
    return {m.group(1): m.group(2).strip().rstrip(";") for m in pattern.finditer(sql_text)}


def load_and_clean(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df.columns = [c.strip() for c in df.columns]

    # Blank TotalCharges occur for brand-new (tenure = 0) customers; impute with 0.0
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce")
    blank_total = int(df["TotalCharges"].isna().sum())
    df["TotalCharges"] = df["TotalCharges"].fillna(0.0)

    df["tenure"] = df["tenure"].astype(int)
    df["SeniorCitizen"] = df["SeniorCitizen"].astype(int)
    df["tenure_band"] = df["tenure"].apply(tenure_band)
    df["addon_count"] = df[ADDON_COLS].apply(lambda r: sum(v == "Yes" for v in r), axis=1)
    df["churn_flag"] = (df["Churn"].str.strip() == "Yes").astype(int)
    df.attrs["blank_total_charges_fixed"] = blank_total
    return df


def build_sqlite(df: pd.DataFrame, db_path: Path) -> sqlite3.Connection:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    customers = df[["customerID", "gender", "SeniorCitizen", "Partner", "Dependents", "tenure", "tenure_band"]].copy()
    customers.columns = ["customer_id", "gender", "senior_citizen", "partner", "dependents", "tenure_months", "tenure_band"]
    customers.to_sql("customers", conn, if_exists="append", index=False)

    services = df[[
        "customerID", "PhoneService", "MultipleLines", "InternetService",
        "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
        "StreamingTV", "StreamingMovies", "addon_count",
    ]].copy()
    services.columns = [
        "customer_id", "phone_service", "multiple_lines", "internet_service",
        "online_security", "online_backup", "device_protection", "tech_support",
        "streaming_tv", "streaming_movies", "addon_count",
    ]
    services.to_sql("services", conn, if_exists="append", index=False)

    billing = df[["customerID", "Contract", "PaperlessBilling", "PaymentMethod", "MonthlyCharges", "TotalCharges", "churn_flag"]].copy()
    billing.columns = ["customer_id", "contract", "paperless_billing", "payment_method", "monthly_charges", "total_charges", "churn"]
    billing.to_sql("billing", conn, if_exists="append", index=False)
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
    df = load_and_clean(DATA_PATH)
    conn = build_sqlite(df, DB_PATH)
    try:
        results = run_queries(conn)
    finally:
        conn.close()

    results["data_quality"] = {
        "rows_loaded": int(len(df)),
        "duplicate_customers": int(df["customerID"].duplicated().sum()),
        "blank_total_charges_fixed": df.attrs["blank_total_charges_fixed"],
    }
    OUTPUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved verified SQL results to {OUTPUT_JSON}")


if __name__ == "__main__":
    main()

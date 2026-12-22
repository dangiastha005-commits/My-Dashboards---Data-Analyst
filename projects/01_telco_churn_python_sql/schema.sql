-- Normalized SQLite schema for IBM Telco Customer Churn
-- Source (Kaggle): blastchar/telco-customer-churn

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS billing;
DROP TABLE IF EXISTS services;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id     TEXT PRIMARY KEY,
    gender          TEXT NOT NULL,
    senior_citizen  INTEGER NOT NULL CHECK (senior_citizen IN (0, 1)),
    partner         TEXT NOT NULL,
    dependents      TEXT NOT NULL,
    tenure_months   INTEGER NOT NULL CHECK (tenure_months >= 0),
    tenure_band     TEXT NOT NULL
);

CREATE TABLE services (
    customer_id       TEXT PRIMARY KEY,
    phone_service     TEXT NOT NULL,
    multiple_lines    TEXT NOT NULL,
    internet_service  TEXT NOT NULL,
    online_security   TEXT NOT NULL,
    online_backup     TEXT NOT NULL,
    device_protection TEXT NOT NULL,
    tech_support      TEXT NOT NULL,
    streaming_tv      TEXT NOT NULL,
    streaming_movies  TEXT NOT NULL,
    addon_count       INTEGER NOT NULL CHECK (addon_count >= 0),
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
);

CREATE TABLE billing (
    customer_id       TEXT PRIMARY KEY,
    contract          TEXT NOT NULL,
    paperless_billing TEXT NOT NULL,
    payment_method    TEXT NOT NULL,
    monthly_charges   REAL NOT NULL CHECK (monthly_charges >= 0),
    total_charges     REAL NOT NULL CHECK (total_charges >= 0),
    churn             INTEGER NOT NULL CHECK (churn IN (0, 1)),
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
);

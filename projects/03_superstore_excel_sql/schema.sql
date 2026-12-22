-- Normalized SQLite schema for Sample Superstore Sales (Excel + SQL Project)
-- Source (Kaggle): vivek468/superstore-dataset-final

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id   TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    segment       TEXT NOT NULL
);

CREATE TABLE products (
    product_id   TEXT PRIMARY KEY,
    category     TEXT NOT NULL,
    sub_category TEXT NOT NULL,
    product_name TEXT NOT NULL
);

CREATE TABLE order_items (
    row_id       INTEGER PRIMARY KEY,
    order_id     TEXT NOT NULL,
    order_date   TEXT NOT NULL,
    order_year   INTEGER NOT NULL,
    order_month  INTEGER NOT NULL,
    ship_date    TEXT NOT NULL,
    ship_days    INTEGER NOT NULL,
    ship_mode    TEXT NOT NULL,
    customer_id  TEXT NOT NULL,
    country      TEXT NOT NULL,
    city         TEXT NOT NULL,
    state        TEXT NOT NULL,
    region       TEXT NOT NULL,
    product_id   TEXT NOT NULL,
    sales        REAL NOT NULL,
    quantity     INTEGER NOT NULL,
    discount     REAL NOT NULL,
    profit       REAL NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
    FOREIGN KEY (product_id) REFERENCES products (product_id)
);

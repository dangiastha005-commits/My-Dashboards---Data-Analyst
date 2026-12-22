-- Analytical SQL Queries: Sample Superstore Sales (Excel + SQL)
-- Demonstrates JOINs, CTEs, LAG() YoY growth, discount erosion, and profitability ranking.

-- 1. Executive KPIs
-- name: kpis
SELECT
    ROUND(SUM(sales), 2)                                    AS total_sales,
    ROUND(SUM(profit), 2)                                   AS total_profit,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2)              AS profit_margin_pct,
    COUNT(DISTINCT order_id)                                AS total_orders,
    COUNT(DISTINCT customer_id)                             AS unique_customers,
    COUNT(*)                                                AS line_items,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2)         AS avg_order_value,
    ROUND(100.0 * AVG(discount), 2)                         AS avg_discount_pct,
    ROUND(AVG(ship_days), 1)                                AS avg_ship_days,
    MIN(order_year)                                         AS min_year,
    MAX(order_year)                                         AS max_year
FROM order_items;

-- 2. Yearly Sales, Profit & YoY Growth (LAG window function)
-- name: by_year
WITH yearly AS (
    SELECT
        order_year,
        COUNT(DISTINCT order_id)                            AS orders,
        ROUND(SUM(sales), 2)                                AS sales,
        ROUND(SUM(profit), 2)                               AS profit,
        ROUND(100.0 * SUM(profit) / SUM(sales), 2)          AS margin_pct
    FROM order_items
    GROUP BY order_year
)
SELECT
    order_year,
    orders,
    sales,
    profit,
    margin_pct,
    ROUND(100.0 * (sales - LAG(sales) OVER (ORDER BY order_year))
          / NULLIF(LAG(sales) OVER (ORDER BY order_year), 0), 1) AS sales_yoy_pct
FROM yearly
ORDER BY order_year;

-- 3. Regional Performance
-- name: by_region
SELECT
    region,
    COUNT(DISTINCT order_id)                                AS orders,
    ROUND(SUM(sales), 2)                                    AS sales,
    ROUND(SUM(profit), 2)                                   AS profit,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2)              AS margin_pct,
    ROUND(100.0 * AVG(discount), 2)                         AS avg_discount_pct
FROM order_items
GROUP BY region
ORDER BY profit DESC;

-- 4. Category Performance
-- name: by_category
SELECT
    p.category,
    COUNT(DISTINCT oi.order_id)                             AS orders,
    ROUND(SUM(oi.sales), 2)                                 AS sales,
    ROUND(SUM(oi.profit), 2)                                AS profit,
    ROUND(100.0 * SUM(oi.profit) / SUM(oi.sales), 2)        AS margin_pct,
    ROUND(100.0 * AVG(oi.discount), 2)                      AS avg_discount_pct
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY profit DESC;

-- 5. Sub-Category Performance (identifying profit winners vs money losers)
-- name: by_subcategory
SELECT
    p.sub_category,
    p.category,
    ROUND(SUM(oi.sales), 2)                                 AS sales,
    ROUND(SUM(oi.profit), 2)                                AS profit,
    ROUND(100.0 * SUM(oi.profit) / SUM(oi.sales), 2)        AS margin_pct,
    ROUND(100.0 * AVG(oi.discount), 1)                      AS avg_discount_pct
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.sub_category, p.category
ORDER BY profit DESC;

-- 6. Discount Impact on Profit Margin
-- name: by_discount
SELECT
    CASE
        WHEN discount = 0    THEN '0% (No discount)'
        WHEN discount <= 0.2 THEN '1-20%'
        WHEN discount <= 0.4 THEN '21-40%'
        ELSE '41%+ (Heavy)'
    END                                                     AS discount_band,
    COUNT(*)                                                AS line_items,
    ROUND(SUM(sales), 2)                                    AS sales,
    ROUND(SUM(profit), 2)                                   AS profit,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2)              AS margin_pct
FROM order_items
GROUP BY discount_band
ORDER BY CASE discount_band
    WHEN '0% (No discount)' THEN 1
    WHEN '1-20%'            THEN 2
    WHEN '21-40%'           THEN 3
    ELSE 4
END;

-- 7. Customer Segment Performance
-- name: by_segment
SELECT
    c.segment,
    COUNT(DISTINCT oi.customer_id)                          AS customers,
    COUNT(DISTINCT oi.order_id)                             AS orders,
    ROUND(SUM(oi.sales), 2)                                 AS sales,
    ROUND(SUM(oi.profit), 2)                                AS profit,
    ROUND(100.0 * SUM(oi.profit) / SUM(oi.sales), 2)        AS margin_pct
FROM order_items oi
JOIN customers c ON oi.customer_id = c.customer_id
GROUP BY c.segment
ORDER BY sales DESC;

-- 8. Top 5 States by Loss (where discounts hurt most)
-- name: worst_states
SELECT
    state,
    region,
    ROUND(SUM(sales), 2)                                    AS sales,
    ROUND(SUM(profit), 2)                                   AS profit,
    ROUND(100.0 * SUM(profit) / SUM(sales), 2)              AS margin_pct,
    ROUND(100.0 * AVG(discount), 1)                         AS avg_discount_pct
FROM order_items
GROUP BY state, region
HAVING SUM(profit) < 0
ORDER BY profit ASC
LIMIT 6;

-- 9. Monthly Sales Pattern (all years combined)
-- name: by_month
SELECT
    order_month,
    ROUND(SUM(sales), 2)                                    AS sales,
    ROUND(SUM(profit), 2)                                   AS profit
FROM order_items
GROUP BY order_month
ORDER BY order_month;

-- Analytical SQL Queries: Telco Customer Churn
-- Demonstrates JOINs, CTEs, CASE bucketing, window functions, and revenue-at-risk analysis.

-- 1. Executive KPIs
-- name: kpis
SELECT
    COUNT(*)                                                AS total_customers,
    SUM(b.churn)                                            AS churned_customers,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(AVG(b.monthly_charges), 2)                        AS avg_monthly_charge,
    ROUND(SUM(b.monthly_charges), 2)                        AS total_mrr,
    ROUND(SUM(CASE WHEN b.churn = 1 THEN b.monthly_charges ELSE 0 END), 2) AS churned_mrr,
    ROUND(100.0 * SUM(CASE WHEN b.churn = 1 THEN b.monthly_charges ELSE 0 END)
          / SUM(b.monthly_charges), 2)                      AS pct_mrr_lost,
    ROUND(AVG(c.tenure_months), 1)                          AS avg_tenure_months
FROM customers c
JOIN billing b ON c.customer_id = b.customer_id;

-- 2. Churn by Contract Type
-- name: by_contract
SELECT
    b.contract,
    COUNT(*)                                                AS customers,
    SUM(b.churn)                                            AS churned,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(AVG(b.monthly_charges), 2)                        AS avg_monthly_charge,
    ROUND(SUM(CASE WHEN b.churn = 1 THEN b.monthly_charges ELSE 0 END), 2) AS lost_mrr,
    ROUND(100.0 * SUM(CASE WHEN b.churn = 1 THEN b.monthly_charges ELSE 0 END)
          / SUM(SUM(CASE WHEN b.churn = 1 THEN b.monthly_charges ELSE 0 END)) OVER (), 2) AS share_of_lost_mrr_pct
FROM billing b
GROUP BY b.contract
ORDER BY churn_rate_pct DESC;

-- 3. Churn by Tenure Cohort
-- name: by_tenure
SELECT
    c.tenure_band,
    COUNT(*)                                                AS customers,
    SUM(b.churn)                                            AS churned,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(AVG(b.monthly_charges), 2)                        AS avg_monthly_charge
FROM customers c
JOIN billing b ON c.customer_id = b.customer_id
GROUP BY c.tenure_band
ORDER BY CASE c.tenure_band
    WHEN '0-6 mo'   THEN 1
    WHEN '7-12 mo'  THEN 2
    WHEN '13-24 mo' THEN 3
    WHEN '25-48 mo' THEN 4
    ELSE 5
END;

-- 4. Churn by Internet Service & Tech Support
-- name: by_internet_support
SELECT
    s.internet_service,
    s.tech_support,
    COUNT(*)                                                AS customers,
    SUM(b.churn)                                            AS churned,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(AVG(b.monthly_charges), 2)                        AS avg_monthly_charge
FROM services s
JOIN billing b ON s.customer_id = b.customer_id
GROUP BY s.internet_service, s.tech_support
ORDER BY churn_rate_pct DESC;

-- 5. Churn by Payment Method
-- name: by_payment
SELECT
    b.payment_method,
    COUNT(*)                                                AS customers,
    SUM(b.churn)                                            AS churned,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(SUM(CASE WHEN b.churn = 1 THEN b.monthly_charges ELSE 0 END), 2) AS lost_mrr
FROM billing b
GROUP BY b.payment_method
ORDER BY churn_rate_pct DESC;

-- 6. Churn by Number of Add-On Services (OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport)
-- name: by_addons
SELECT
    s.addon_count,
    COUNT(*)                                                AS customers,
    SUM(b.churn)                                            AS churned,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(AVG(b.monthly_charges), 2)                        AS avg_monthly_charge
FROM services s
JOIN billing b ON s.customer_id = b.customer_id
GROUP BY s.addon_count
ORDER BY s.addon_count;

-- 7. Top High-Risk Customer Segments (CTE + RANK window function)
-- name: risk_segments
WITH segmented AS (
    SELECT
        b.contract,
        s.internet_service,
        CASE WHEN c.tenure_months <= 12 THEN '0-12 mo' ELSE '13+ mo' END AS tenure_group,
        b.monthly_charges,
        b.churn
    FROM customers c
    JOIN services s ON c.customer_id = s.customer_id
    JOIN billing b  ON c.customer_id = b.customer_id
),
agg AS (
    SELECT
        contract,
        internet_service,
        tenure_group,
        COUNT(*)                                                AS customers,
        SUM(churn)                                              AS churned,
        ROUND(100.0 * AVG(churn), 2)                            AS churn_rate_pct,
        ROUND(SUM(CASE WHEN churn = 1 THEN monthly_charges ELSE 0 END), 2) AS lost_mrr
    FROM segmented
    GROUP BY contract, internet_service, tenure_group
    HAVING COUNT(*) >= 100
)
SELECT
    *,
    RANK() OVER (ORDER BY lost_mrr DESC) AS mrr_risk_rank
FROM agg
ORDER BY lost_mrr DESC
LIMIT 6;

-- 8. Senior Citizen & Household Comparison
-- name: demographics
SELECT
    CASE WHEN c.senior_citizen = 1 THEN 'Senior (65+)' ELSE 'Non-senior' END AS segment,
    COUNT(*)                                                AS customers,
    ROUND(100.0 * AVG(b.churn), 2)                          AS churn_rate_pct,
    ROUND(AVG(b.monthly_charges), 2)                        AS avg_monthly_charge
FROM customers c
JOIN billing b ON c.customer_id = b.customer_id
GROUP BY c.senior_citizen
UNION ALL
SELECT
    CASE WHEN c.partner = 'Yes' OR c.dependents = 'Yes' THEN 'With partner/dependents' ELSE 'Single (no dependents)' END,
    COUNT(*),
    ROUND(100.0 * AVG(b.churn), 2),
    ROUND(AVG(b.monthly_charges), 2)
FROM customers c
JOIN billing b ON c.customer_id = b.customer_id
GROUP BY CASE WHEN c.partner = 'Yes' OR c.dependents = 'Yes' THEN 'With partner/dependents' ELSE 'Single (no dependents)' END;

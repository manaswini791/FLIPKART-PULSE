-- FLIPKART PULSE
-- EXECUTIVE BUSINESS KPIs

-- 1. Executive KPI dashboard
SELECT *
FROM analytics.vw_executive_kpis;

-- 2. Freight cost analysis
SELECT *
FROM analytics.vw_freight_analysis
ORDER BY late_delivery_percentage DESC;

-- 3. Payment method analysis
SELECT *
FROM analytics.vw_payment_analysis
ORDER BY total_payment_value DESC;

-- 4. Overall customer satisfaction
SELECT
    COUNT(*) AS total_orders_with_reviews,
    ROUND(AVG(average_review_score), 2)
        AS average_review_score
FROM analytics.vw_order_fact
WHERE average_review_score IS NOT NULL;

-- 5. Order and payment reconciliation
SELECT
    COUNT(*) AS total_orders,
    SUM(total_product_value) AS product_value,
    SUM(total_freight_value) AS freight_value,
    SUM(total_payment_value) AS payment_value
FROM analytics.vw_order_fact;

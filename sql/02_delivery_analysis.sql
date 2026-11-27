-- FLIPKART PULSE
-- DELIVERY PERFORMANCE ANALYSIS

-- 1. Executive delivery KPIs
SELECT *
FROM analytics.vw_executive_kpis;

-- 2. Delivery performance by state
SELECT
    customer_state,
    trusted_orders,
    on_time_orders,
    late_orders,
    late_delivery_percentage,
    average_delivery_days
FROM analytics.vw_state_performance
ORDER BY late_delivery_percentage DESC;

-- 3. Monthly order and delivery performance
SELECT
    DATE_TRUNC('month', purchase_timestamp) AS purchase_month,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (
        WHERE refined_delivery_status = 'ON_TIME'
    ) AS on_time_orders,
    COUNT(*) FILTER (
        WHERE refined_delivery_status = 'LATE'
    ) AS late_orders
FROM analytics.vw_order_fact
GROUP BY 1
ORDER BY 1;

-- 4. Delivery performance distribution
SELECT
    refined_delivery_status,
    COUNT(*) AS total_orders,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.vw_order_fact
GROUP BY refined_delivery_status
ORDER BY total_orders DESC;

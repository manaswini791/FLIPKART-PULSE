-- FLIPKART PULSE
-- SELLER PERFORMANCE ANALYSIS

-- 1. Seller performance
SELECT
    seller_id,
    seller_city,
    seller_state,
    seller_associated_orders,
    on_time_orders,
    late_orders,
    late_delivery_percentage,
    average_delivery_days
FROM analytics.vw_seller_performance
ORDER BY late_delivery_percentage DESC;

-- 2. Top 10 sellers by late delivery percentage
SELECT *
FROM analytics.vw_seller_performance
WHERE seller_associated_orders >= 10
ORDER BY late_delivery_percentage DESC
LIMIT 10;

-- 3. Seller performance by state
SELECT
    seller_state,
    COUNT(DISTINCT seller_id) AS total_sellers,
    SUM(seller_associated_orders) AS seller_order_associations,
    SUM(late_orders) AS late_orders,
    ROUND(
        100.0 * SUM(late_orders) /
        NULLIF(
            SUM(on_time_orders) + SUM(late_orders),
            0
        ),
        2
    ) AS late_delivery_percentage
FROM analytics.vw_seller_performance
GROUP BY seller_state
ORDER BY late_delivery_percentage DESC;

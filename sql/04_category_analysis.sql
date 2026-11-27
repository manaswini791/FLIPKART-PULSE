-- FLIPKART PULSE
-- PRODUCT CATEGORY ANALYSIS

-- 1. Category delivery performance
SELECT *
FROM analytics.vw_category_performance
ORDER BY late_delivery_percentage DESC;

-- 2. Highest late delivery categories
SELECT
    product_category,
    category_order_count,
    on_time_orders,
    late_orders,
    late_delivery_percentage,
    average_delivery_days
FROM analytics.vw_category_performance
WHERE category_order_count >= 50
ORDER BY late_delivery_percentage DESC;

-- 3. Category sales and order information
SELECT
    product_category,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT(*) AS order_items,
    ROUND(SUM(price), 2) AS product_value,
    ROUND(SUM(freight_value), 2) AS freight_value
FROM analytics.vw_order_item_fact
GROUP BY product_category
ORDER BY product_value DESC;

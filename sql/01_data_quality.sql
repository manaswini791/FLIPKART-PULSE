-- FLIPKART PULSE
-- DATA QUALITY ANALYSIS

-- 1. Overall order status distribution
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM staging.orders_quality
GROUP BY order_status
ORDER BY total_orders DESC;

-- 2. Refined delivery status distribution
SELECT
    refined_delivery_status,
    COUNT(*) AS total_orders
FROM staging.orders_quality
GROUP BY refined_delivery_status
ORDER BY total_orders DESC;

-- 3. Delivery timeline anomalies
SELECT
    COUNT(*) FILTER (
        WHERE carrier_before_purchase_flag = TRUE
    ) AS carrier_before_purchase,

    COUNT(*) FILTER (
        WHERE customer_before_carrier_flag = TRUE
    ) AS customer_before_carrier,

    COUNT(*) FILTER (
        WHERE missing_customer_delivery_flag = TRUE
    ) AS missing_customer_delivery,

    COUNT(*) FILTER (
        WHERE missing_carrier_delivery_flag = TRUE
    ) AS missing_carrier_delivery,

    COUNT(*) FILTER (
        WHERE missing_approval_flag = TRUE
    ) AS missing_approval

FROM staging.orders_quality;

-- 4. Trusted delivery eligibility
SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (
        WHERE trusted_delivery_eligible = TRUE
    ) AS trusted_orders,
    COUNT(*) FILTER (
        WHERE trusted_delivery_eligible = FALSE
    ) AS excluded_orders
FROM staging.orders_quality;

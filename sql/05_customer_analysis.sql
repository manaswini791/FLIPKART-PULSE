-- FLIPKART PULSE
-- CUSTOMER SATISFACTION ANALYSIS

-- 1. Customer satisfaction by delivery status
SELECT *
FROM analytics.vw_customer_satisfaction
ORDER BY refined_delivery_status;

-- 2. Review score distribution
SELECT
    review_score,
    COUNT(*) AS review_count,
    ROUND(AVG(review_score), 2) AS average_score
FROM staging.reviews
WHERE review_score IS NOT NULL
GROUP BY review_score
ORDER BY review_score;

-- 3. Average customer review score
SELECT
    ROUND(AVG(review_score), 2) AS average_review_score,
    COUNT(*) AS total_reviews
FROM staging.reviews;

-- 4. Customer state distribution
SELECT
    customer_state,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM analytics.vw_customer_dimension
GROUP BY customer_state
ORDER BY unique_customers DESC;

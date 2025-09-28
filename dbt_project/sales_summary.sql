{{ config(materialized='table') }}

SELECT
    category,
    COUNT(*) AS total_sales,
    ROUND(AVG(price), 2) AS avg_price,
    SUM(quantity) AS total_quantity
FROM {{ ref('sales_cleaned') }}
GROUP BY category
ORDER BY total_sales DESC
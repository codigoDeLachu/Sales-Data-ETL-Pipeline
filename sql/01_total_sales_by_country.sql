-- Total sales by country
-- Shows revenue breakdown by region

SELECT
    "Country",
    COUNT(DISTINCT "Invoice") AS total_orders,
    SUM("Quantity") AS total_items_sold,
    ROUND(SUM("Quantity" * "Price")::numeric, 2) AS total_revenue
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%'
GROUP BY "Country"
ORDER BY total_revenue DESC;

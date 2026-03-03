-- Monthly revenue trends
-- Sales over time analysis

SELECT
    DATE_TRUNC('month', "InvoiceDate") AS month,
    COUNT(DISTINCT "Invoice") AS total_orders,
    COUNT(DISTINCT "Customer ID") AS unique_customers,
    SUM("Quantity") AS total_items_sold,
    ROUND(SUM("Quantity" * "Price")::numeric, 2) AS total_revenue
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%'
GROUP BY DATE_TRUNC('month', "InvoiceDate")
ORDER BY month;

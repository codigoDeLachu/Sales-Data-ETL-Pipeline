-- Cancellation rate analysis
-- Percentage of cancelled orders

WITH order_stats AS (
    SELECT
        COUNT(DISTINCT "Invoice") AS total_invoices,
        COUNT(DISTINCT CASE WHEN "Invoice" LIKE 'C%' THEN "Invoice" END) AS cancelled_invoices
    FROM online_retail
)
SELECT
    total_invoices,
    cancelled_invoices,
    total_invoices - cancelled_invoices AS completed_invoices,
    ROUND((cancelled_invoices::numeric / total_invoices) * 100, 2) AS cancellation_rate_pct
FROM order_stats;

-- Cancellation rate by country
SELECT
    "Country",
    COUNT(DISTINCT "Invoice") AS total_invoices,
    COUNT(DISTINCT CASE WHEN "Invoice" LIKE 'C%' THEN "Invoice" END) AS cancelled_invoices,
    ROUND(
        (COUNT(DISTINCT CASE WHEN "Invoice" LIKE 'C%' THEN "Invoice" END)::numeric /
        COUNT(DISTINCT "Invoice")) * 100, 2
    ) AS cancellation_rate_pct
FROM online_retail
GROUP BY "Country"
HAVING COUNT(DISTINCT "Invoice") > 100
ORDER BY cancellation_rate_pct DESC;

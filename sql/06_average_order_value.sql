-- Average order value analysis
-- Revenue per transaction

-- Overall average order value
SELECT
    COUNT(DISTINCT "Invoice") AS total_orders,
    ROUND(SUM("Quantity" * "Price")::numeric, 2) AS total_revenue,
    ROUND((SUM("Quantity" * "Price") / COUNT(DISTINCT "Invoice"))::numeric, 2) AS avg_order_value
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%';

-- Average order value by country
SELECT
    "Country",
    COUNT(DISTINCT "Invoice") AS total_orders,
    ROUND(SUM("Quantity" * "Price")::numeric, 2) AS total_revenue,
    ROUND((SUM("Quantity" * "Price") / COUNT(DISTINCT "Invoice"))::numeric, 2) AS avg_order_value
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%'
GROUP BY "Country"
HAVING COUNT(DISTINCT "Invoice") > 50
ORDER BY avg_order_value DESC;

-- Average order value by month
SELECT
    DATE_TRUNC('month', "InvoiceDate") AS month,
    COUNT(DISTINCT "Invoice") AS total_orders,
    ROUND((SUM("Quantity" * "Price") / COUNT(DISTINCT "Invoice"))::numeric, 2) AS avg_order_value
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%'
GROUP BY DATE_TRUNC('month', "InvoiceDate")
ORDER BY month;

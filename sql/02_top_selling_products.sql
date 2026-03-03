-- Top selling products
-- Most popular items by quantity and revenue

-- Top 20 by quantity sold
SELECT
    "StockCode",
    "Description",
    SUM("Quantity") AS total_quantity_sold,
    ROUND(SUM("Quantity" * "Price")::numeric, 2) AS total_revenue
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%'
    AND "Quantity" > 0
GROUP BY "StockCode", "Description"
ORDER BY total_quantity_sold DESC
LIMIT 20;

-- Top 20 by revenue
SELECT
    "StockCode",
    "Description",
    SUM("Quantity") AS total_quantity_sold,
    ROUND(SUM("Quantity" * "Price")::numeric, 2) AS total_revenue
FROM online_retail
WHERE "Invoice" NOT LIKE 'C%'
    AND "Quantity" > 0
GROUP BY "StockCode", "Description"
ORDER BY total_revenue DESC
LIMIT 20;

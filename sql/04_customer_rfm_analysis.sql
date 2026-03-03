-- Customer RFM Analysis
-- Recency, Frequency, Monetary segmentation

WITH customer_rfm AS (
    SELECT
        "Customer ID",
        -- Recency: days since last purchase
        CURRENT_DATE - MAX("InvoiceDate")::date AS recency_days,
        -- Frequency: number of orders
        COUNT(DISTINCT "Invoice") AS frequency,
        -- Monetary: total spend
        ROUND(SUM("Quantity" * "Price")::numeric, 2) AS monetary
    FROM online_retail
    WHERE "Invoice" NOT LIKE 'C%'
        AND "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
),
rfm_scores AS (
    SELECT
        "Customer ID",
        recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM customer_rfm
)
SELECT
    "Customer ID",
    recency_days,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    CONCAT(r_score, f_score, m_score) AS rfm_segment
FROM rfm_scores
ORDER BY monetary DESC
LIMIT 100;

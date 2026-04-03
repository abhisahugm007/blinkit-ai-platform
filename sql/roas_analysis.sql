WITH daily_revenue AS (
    SELECT 
        DATE(order_date) AS date,
        SUM(order_total) AS revenue
    FROM orders
    GROUP BY DATE(order_date)
),

daily_spend AS (
    SELECT 
        date,
        SUM(spend) AS spend
    FROM marketing
    GROUP BY date
)

SELECT 
    r.date,
    r.revenue,
    s.spend,
    CASE 
        WHEN s.spend = 0 THEN 0
        ELSE r.revenue / s.spend
    END AS roas
FROM daily_revenue r
LEFT JOIN daily_spend s
ON r.date = s.date;
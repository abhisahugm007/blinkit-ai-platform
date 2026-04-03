CREATE OR REPLACE VIEW master_view AS

WITH orders_clean AS (
    SELECT
        order_id,
        DATE(order_date::timestamp) AS order_date,
        order_total,

        EXTRACT(EPOCH FROM 
            (actual_delivery_time::timestamp - promised_delivery_time::timestamp)
        ) / 60 AS delay_minutes

    FROM blinkit_orders
),

daily_orders AS (
    SELECT
        order_date,
        COUNT(order_id) AS total_orders,
        SUM(order_total) AS revenue,
        AVG(delay_minutes) AS avg_delay,
        SUM(CASE WHEN delay_minutes > 5 THEN 1 ELSE 0 END) AS late_orders
    FROM orders_clean
    GROUP BY order_date
),

daily_marketing AS (
    SELECT
        DATE(date::timestamp) AS date,
        SUM(spend) AS spend,
        SUM(impressions) AS impressions,
        SUM(clicks) AS clicks,
        SUM(conversions) AS conversions
    FROM blinkit_marketing_performance
    GROUP BY DATE(date::timestamp)
)

SELECT
    o.order_date AS date,
    o.revenue,
    COALESCE(m.spend, 0) AS spend,

    CASE 
        WHEN COALESCE(m.spend, 0) = 0 THEN 0
        ELSE o.revenue / m.spend
    END AS roas,

    o.total_orders,
    o.avg_delay,
    o.late_orders,

    m.impressions,
    m.clicks,
    m.conversions

FROM daily_orders o
LEFT JOIN daily_marketing m
ON o.order_date = m.date

ORDER BY date;
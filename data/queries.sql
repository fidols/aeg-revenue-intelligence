-- AEG Presents Revenue Intelligence
-- These queries run against a table named `events` matching the schema in data/simulate.py

-- Query 1: Total revenue and avg sell-through by genre
SELECT
    genre,
    SUM(revenue)            AS total_revenue,
    AVG(sell_through_pct)   AS avg_sell_through_pct,
    COUNT(*)                AS event_count
FROM events
GROUP BY genre
ORDER BY total_revenue DESC;


-- Query 2: Avg sell-through rate and capacity utilization by venue type
SELECT
    venue_type,
    AVG(sell_through_pct)   AS avg_sell_through_pct,
    AVG(venue_capacity)     AS avg_capacity,
    COUNT(*)                AS event_count
FROM events
GROUP BY venue_type
ORDER BY avg_sell_through_pct DESC;


-- Query 3: Top 20 events by revenue
SELECT
    event_id,
    event_name,
    venue_type,
    genre,
    tickets_sold,
    avg_ticket_price,
    revenue
FROM events
ORDER BY revenue DESC
LIMIT 20;

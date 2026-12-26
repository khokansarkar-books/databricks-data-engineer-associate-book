-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Deduplication > Keeping the latest record with a window

SELECT *
FROM retail.silver.orders
QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY ordered_at DESC) = 1;

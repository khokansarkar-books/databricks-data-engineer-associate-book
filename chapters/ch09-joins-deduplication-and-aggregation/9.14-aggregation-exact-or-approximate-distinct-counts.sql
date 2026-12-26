-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Aggregation > Exact or approximate distinct counts

SELECT approx_count_distinct(customer_id, 0.01) FROM retail.silver.orders;

-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Multi-key and broadcast joins > Broadcast joins

SELECT /*+ BROADCAST(c) */ o.order_id, c.region
FROM retail.silver.orders o JOIN retail.silver.customers c USING (customer_id);

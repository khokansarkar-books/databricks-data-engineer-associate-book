-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 4: See a multi-key join multiply rows

%sql
SELECT 'inner join' AS method, count(*) AS row_count
FROM retail.silver.orders o
JOIN retail.silver.event_items e
  ON o.customer_id = e.customer_id AND o.product_id = e.product_id
UNION ALL
SELECT 'left semi join', count(*)
FROM retail.silver.orders o
LEFT SEMI JOIN retail.silver.event_items e
  ON o.customer_id = e.customer_id AND o.product_id = e.product_id;

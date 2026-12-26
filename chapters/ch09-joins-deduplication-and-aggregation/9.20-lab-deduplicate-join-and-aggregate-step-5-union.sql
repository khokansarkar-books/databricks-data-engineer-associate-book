-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 5: Union and union all

%sql
SELECT count(*) FROM (
  SELECT order_id FROM retail.bronze.orders WHERE ordered_at LIKE '2026-01-01%'
  UNION ALL
  SELECT order_id FROM retail.bronze.orders WHERE ordered_at LIKE '2026-01-01%');

SELECT count(*) FROM (
  SELECT order_id FROM retail.bronze.orders WHERE ordered_at LIKE '2026-01-01%'
  UNION
  SELECT order_id FROM retail.bronze.orders WHERE ordered_at LIKE '2026-01-01%');

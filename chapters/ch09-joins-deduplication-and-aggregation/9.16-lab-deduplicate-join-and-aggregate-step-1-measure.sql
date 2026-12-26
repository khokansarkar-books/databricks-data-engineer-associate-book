-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 1: Measure the duplicates

%sql
SELECT (SELECT count(*) FROM retail.silver.orders)                           AS total_rows,
       (SELECT count(*) FROM (SELECT DISTINCT * FROM retail.silver.orders))   AS distinct_rows,
       (SELECT count(DISTINCT order_id) FROM retail.silver.orders)            AS distinct_orders;

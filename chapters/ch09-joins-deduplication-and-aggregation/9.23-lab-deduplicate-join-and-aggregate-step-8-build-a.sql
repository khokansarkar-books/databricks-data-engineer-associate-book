-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 8: Build a complete grid with a cross join

%sql
SELECT r.region, d.order_date
FROM (SELECT DISTINCT region FROM retail.silver.customers) r
CROSS JOIN (SELECT DISTINCT order_date FROM retail.silver.orders) d
ORDER BY r.region, d.order_date;

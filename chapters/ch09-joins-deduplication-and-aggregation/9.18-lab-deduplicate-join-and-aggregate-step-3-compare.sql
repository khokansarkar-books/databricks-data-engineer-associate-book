-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 3: Compare join types

%sql
SELECT 'inner' AS join_type, count(*) AS row_count
FROM retail.silver.orders o JOIN retail.silver.customers c USING (customer_id)
UNION ALL
SELECT 'left', count(*)
FROM retail.silver.orders o LEFT JOIN retail.silver.customers c USING (customer_id)
UNION ALL
SELECT 'customers without orders', count(*)
FROM retail.silver.customers c LEFT ANTI JOIN retail.silver.orders o USING (customer_id);

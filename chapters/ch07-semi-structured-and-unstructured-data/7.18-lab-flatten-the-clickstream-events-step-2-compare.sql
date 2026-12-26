-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Lab 7: Flatten the clickstream events > Step 2: Compare explode and explode\_outer

%sql
SELECT 'explode' AS method, count(*) AS row_count
FROM retail.bronze.events LATERAL VIEW explode(items) AS item
UNION ALL
SELECT 'explode_outer', count(*)
FROM retail.bronze.events LATERAL VIEW explode_outer(items) AS item;

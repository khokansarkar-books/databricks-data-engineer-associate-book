-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 2: Deduplicate silver orders

%sql
CREATE OR REPLACE TABLE retail.silver.orders AS
SELECT *
FROM retail.silver.orders
QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY ordered_at DESC) = 1;

SELECT count(*) FROM retail.silver.orders;

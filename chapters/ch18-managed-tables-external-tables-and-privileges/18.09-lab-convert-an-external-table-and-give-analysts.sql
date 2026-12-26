-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part A: Drop and recover a managed table (Free Edition)

DROP TABLE retail.silver.orders_copy;
SHOW TABLES DROPPED IN retail.silver;
UNDROP TABLE retail.silver.orders_copy;
SELECT count(*) FROM retail.silver.orders_copy;

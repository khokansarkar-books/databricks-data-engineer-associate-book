-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part A: Drop and recover a managed table (Free Edition)

CREATE TABLE retail.silver.orders_copy AS SELECT * FROM retail.silver.orders;
DESCRIBE TABLE EXTENDED retail.silver.orders_copy;

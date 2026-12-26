-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace)

ALTER TABLE retail.bronze.legacy_orders SET MANAGED;
DESCRIBE TABLE EXTENDED retail.bronze.legacy_orders;

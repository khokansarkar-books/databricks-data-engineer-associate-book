-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace)

CREATE TABLE retail.bronze.legacy_orders
LOCATION 's3://acme-retail-legacy/orders'
AS SELECT order_id, customer_id, order_date, order_amount FROM retail.silver.orders;

DESCRIBE TABLE EXTENDED retail.bronze.legacy_orders;

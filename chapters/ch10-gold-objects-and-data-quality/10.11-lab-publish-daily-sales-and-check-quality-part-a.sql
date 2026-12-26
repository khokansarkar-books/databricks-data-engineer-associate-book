-- Chapter 10: Gold Objects and Data Quality
-- Section: Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL

CREATE OR REPLACE VIEW retail.gold.customers_directory AS
SELECT customer_id, customer_name, region
FROM retail.silver.customers;

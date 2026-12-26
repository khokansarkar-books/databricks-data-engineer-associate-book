-- Chapter 10: Gold Objects and Data Quality
-- Section: Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL

SELECT region, sum(orders) AS orders FROM retail.gold.daily_sales GROUP BY region ORDER BY region;

UPDATE retail.silver.customers SET region = 'West' WHERE customer_id = 'C0001';
REFRESH MATERIALIZED VIEW retail.gold.daily_sales;

SELECT region, sum(orders) AS orders FROM retail.gold.daily_sales GROUP BY region ORDER BY region;

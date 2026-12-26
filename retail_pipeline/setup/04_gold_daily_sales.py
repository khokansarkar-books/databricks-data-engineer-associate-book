# Databricks notebook source
# Optional, after the first job run: the daily sales materialized view and the customers directory (Lab 10, Steps 1 and 3).

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")

spark.sql(f"""
CREATE OR REPLACE MATERIALIZED VIEW {catalog}.gold.daily_sales
AS SELECT o.order_date,
          c.region,
          count(*)            AS orders,
          sum(o.order_amount) AS sales_amount
FROM {catalog}.silver.orders o
JOIN {catalog}.silver.customers c USING (customer_id)
GROUP BY o.order_date, c.region
""")

spark.sql(f"""
CREATE OR REPLACE VIEW {catalog}.gold.customers_directory AS
SELECT customer_id, customer_name, region
FROM {catalog}.silver.customers
""")

display(spark.sql(f"""
SELECT order_date, sum(orders) AS orders, sum(sales_amount) AS sales_amount
FROM {catalog}.gold.daily_sales
GROUP BY order_date
ORDER BY order_date
"""))
# Expected: 8 days of 200 orders each; 2026-01-01 has 66,359.50 in sales

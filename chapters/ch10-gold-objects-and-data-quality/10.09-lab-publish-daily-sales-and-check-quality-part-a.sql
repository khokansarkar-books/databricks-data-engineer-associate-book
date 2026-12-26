-- Chapter 10: Gold Objects and Data Quality
-- Section: Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL

CREATE OR REPLACE MATERIALIZED VIEW retail.gold.daily_sales
AS SELECT o.order_date,
          c.region,
          count(*)            AS orders,
          sum(o.order_amount) AS sales_amount
FROM retail.silver.orders o
JOIN retail.silver.customers c USING (customer_id)
GROUP BY o.order_date, c.region;

SELECT order_date, sum(orders) AS orders, sum(sales_amount) AS sales_amount
FROM retail.gold.daily_sales
GROUP BY order_date
ORDER BY order_date;

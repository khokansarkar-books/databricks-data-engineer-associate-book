-- Chapter 10: Gold Objects and Data Quality
-- Section: Building gold objects > In Databricks SQL

CREATE OR REPLACE MATERIALIZED VIEW retail.gold.daily_sales
SCHEDULE EVERY 1 HOUR
AS SELECT o.order_date,
          c.region,
          count(*)            AS orders,
          sum(o.order_amount) AS sales_amount
FROM retail.silver.orders o
JOIN retail.silver.customers c USING (customer_id)
GROUP BY o.order_date, c.region;

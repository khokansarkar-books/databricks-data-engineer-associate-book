-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Join types > In SQL and PySpark

SELECT o.order_id, c.customer_name, c.region
FROM retail.silver.orders AS o
LEFT JOIN retail.silver.customers AS c
  ON o.customer_id = c.customer_id;

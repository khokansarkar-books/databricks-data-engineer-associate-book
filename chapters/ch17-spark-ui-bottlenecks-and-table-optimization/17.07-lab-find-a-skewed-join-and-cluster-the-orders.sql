-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition)

CREATE OR REPLACE TABLE retail.silver.orders_clustered
CLUSTER BY (order_date)
AS SELECT * FROM retail.silver.orders;

DESCRIBE DETAIL retail.silver.orders_clustered;

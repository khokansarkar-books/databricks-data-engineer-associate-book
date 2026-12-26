-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition)

ALTER TABLE retail.silver.orders_clustered CLUSTER BY (customer_id);
DESCRIBE DETAIL retail.silver.orders_clustered;

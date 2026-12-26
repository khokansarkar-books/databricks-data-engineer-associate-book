-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Table layout: from partitioning to liquid clustering > Creating a clustered table

CREATE TABLE retail.silver.orders_clustered
CLUSTER BY (order_date)
AS SELECT * FROM retail.silver.orders;

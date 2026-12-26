-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Table layout: from partitioning to liquid clustering > Creating a clustered table

ALTER TABLE retail.silver.orders CLUSTER BY (order_date);

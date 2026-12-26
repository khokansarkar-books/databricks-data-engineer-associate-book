-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Table layout: from partitioning to liquid clustering > Changing keys

ALTER TABLE retail.silver.orders_clustered CLUSTER BY (customer_id);
ALTER TABLE retail.silver.orders_clustered CLUSTER BY NONE;

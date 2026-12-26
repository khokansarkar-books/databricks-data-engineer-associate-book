-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition)

SELECT count(*), sum(order_amount)
FROM retail.silver.orders_clustered
WHERE order_date = '2026-01-05';

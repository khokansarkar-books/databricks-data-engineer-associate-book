-- Chapter 17: Spark UI Bottlenecks and Table Optimization
-- Section: Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition)

SELECT table_name, operation_type, start_time
FROM system.storage.predictive_optimization_operations_history
WHERE catalog_name = 'retail'
ORDER BY start_time DESC
LIMIT 20;

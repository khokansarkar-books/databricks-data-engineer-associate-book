-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Join types > When a join multiplies rows

SELECT customer_id, count(*) FROM retail.silver.customers
GROUP BY customer_id HAVING count(*) > 1;

-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Aggregation > Grouping

SELECT c.region,
       count(*)                       AS orders,
       count(DISTINCT o.customer_id)  AS customers,
       sum(o.order_amount)            AS sales,
       round(avg(o.order_amount), 2)  AS avg_amount
FROM retail.silver.orders AS o
JOIN retail.silver.customers AS c USING (customer_id)
GROUP BY c.region
HAVING count(*) > 100
ORDER BY sales DESC;

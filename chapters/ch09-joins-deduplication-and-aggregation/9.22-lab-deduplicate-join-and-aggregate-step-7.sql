-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Lab 9: Deduplicate, join and aggregate > Step 7: Aggregate sales by region

%sql
SELECT c.region,
       count(*)                          AS orders,
       count(DISTINCT o.customer_id)     AS customers,
       approx_count_distinct(o.customer_id) AS approx_customers,
       sum(o.order_amount)               AS sales,
       round(avg(o.order_amount), 2)     AS avg_amount,
       count(o.order_amount)             AS priced_orders
FROM retail.silver.orders o
JOIN retail.silver.customers c USING (customer_id)
GROUP BY c.region
ORDER BY c.region;

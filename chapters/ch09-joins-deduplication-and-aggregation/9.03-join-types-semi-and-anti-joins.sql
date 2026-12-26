-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Join types > Semi and anti joins

-- Customers who never placed an order
SELECT c.*
FROM retail.silver.customers AS c
LEFT ANTI JOIN retail.silver.orders AS o
  ON c.customer_id = o.customer_id;

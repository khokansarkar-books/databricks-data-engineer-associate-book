-- Chapter 9: Joins, Deduplication and Aggregation
-- Section: Multi-key and broadcast joins > Joining on several columns

SELECT o.order_id, e.event_id
FROM retail.silver.orders AS o
JOIN retail.silver.event_items AS e
  ON  o.customer_id = e.customer_id
  AND o.product_id  = e.product_id;

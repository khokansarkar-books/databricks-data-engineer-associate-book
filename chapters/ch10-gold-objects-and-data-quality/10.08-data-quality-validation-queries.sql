-- Chapter 10: Gold Objects and Data Quality
-- Section: Data quality > Validation queries

SELECT o.order_id
FROM retail.silver.orders o
LEFT ANTI JOIN retail.silver.customers c USING (customer_id);

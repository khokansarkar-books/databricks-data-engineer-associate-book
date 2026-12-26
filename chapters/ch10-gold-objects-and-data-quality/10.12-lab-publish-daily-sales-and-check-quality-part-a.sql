-- Chapter 10: Gold Objects and Data Quality
-- Section: Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL

ALTER TABLE retail.silver.orders ADD CONSTRAINT positive_quantity CHECK (quantity > 0);

INSERT INTO retail.silver.orders (order_id, customer_id, product_id, quantity)
VALUES ('O999999', 'C0001', 'P001', 0);

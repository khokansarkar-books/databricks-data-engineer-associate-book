-- Chapter 10: Gold Objects and Data Quality
-- Section: Data quality > Delta constraints

ALTER TABLE retail.silver.orders ALTER COLUMN order_id SET NOT NULL;
ALTER TABLE retail.silver.orders ADD CONSTRAINT positive_quantity CHECK (quantity > 0);

-- Chapter 8: From Bronze to Silver
-- Section: Shaping columns, rows and tables > Changing a table’s structure

ALTER TABLE retail.silver.orders ADD COLUMN discount DECIMAL(10,2);
ALTER TABLE retail.silver.orders RENAME COLUMN discount TO discount_amount;
ALTER TABLE retail.silver.orders DROP COLUMN discount_amount;
ALTER TABLE retail.silver.orders RENAME TO retail.silver.orders_v2;

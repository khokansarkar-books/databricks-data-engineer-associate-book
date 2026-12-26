-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Lab 7: Flatten the clickstream events > Step 3: Build the silver event items table

%sql
CREATE OR REPLACE TABLE retail.silver.event_items AS
SELECT e.event_id,
       e.customer_id,
       e.device.type    AS device_type,
       item.product_id,
       item.quantity
FROM retail.bronze.events AS e
LATERAL VIEW explode_outer(e.items) AS item;

SELECT count(*) AS rows,
       count(product_id) AS rows_with_product
FROM retail.silver.event_items;

-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Managed and external tables > Storage credentials and external locations

CREATE TABLE retail.bronze.legacy_orders (
  order_id INT, customer_id STRING, order_date DATE, order_amount DECIMAL(10,2))
LOCATION 's3://acme-retail-legacy/orders';

-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace)

DROP TABLE retail.bronze.legacy_orders;
LIST 's3://acme-retail-legacy/orders';

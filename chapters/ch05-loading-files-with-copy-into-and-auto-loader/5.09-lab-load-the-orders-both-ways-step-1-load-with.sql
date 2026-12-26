-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: Lab 5: Load the orders both ways > Step 1: Load with COPY INTO

%sql
CREATE TABLE IF NOT EXISTS retail.bronze.orders_copy;

COPY INTO retail.bronze.orders_copy
FROM '/Volumes/retail/bronze/landing/orders'
FILEFORMAT = CSV
FORMAT_OPTIONS ('header' = 'true', 'inferSchema' = 'true')
COPY_OPTIONS ('mergeSchema' = 'true');

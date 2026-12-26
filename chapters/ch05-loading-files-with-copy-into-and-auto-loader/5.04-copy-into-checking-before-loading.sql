-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: COPY INTO > Checking before loading

COPY INTO retail.bronze.orders_copy
FROM '/Volumes/retail/bronze/landing/orders'
FILEFORMAT = CSV
VALIDATE 15 ROWS
FORMAT_OPTIONS ('header' = 'true');

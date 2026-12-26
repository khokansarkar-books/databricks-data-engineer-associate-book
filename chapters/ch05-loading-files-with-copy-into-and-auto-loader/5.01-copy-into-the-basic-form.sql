-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: COPY INTO > The basic form

COPY INTO retail.bronze.orders_copy
FROM '/Volumes/retail/bronze/landing/orders'
FILEFORMAT = CSV
FORMAT_OPTIONS ('header' = 'true', 'inferSchema' = 'true')
COPY_OPTIONS ('mergeSchema' = 'true');

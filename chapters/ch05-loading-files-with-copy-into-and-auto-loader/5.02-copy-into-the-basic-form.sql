-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: COPY INTO > The basic form

COPY INTO retail.bronze.orders_copy
FROM (
  SELECT *, _metadata.file_path AS source_file
  FROM '/Volumes/retail/bronze/landing/orders'
)
FILEFORMAT = CSV
FORMAT_OPTIONS ('header' = 'true');

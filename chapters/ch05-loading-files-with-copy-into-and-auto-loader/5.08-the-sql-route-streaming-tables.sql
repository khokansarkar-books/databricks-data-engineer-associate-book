-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: The SQL route: streaming tables

CREATE OR REFRESH STREAMING TABLE retail.bronze.orders_st
AS SELECT *
FROM STREAM read_files(
  '/Volumes/retail/bronze/landing/orders',
  format => 'csv',
  header => true
);

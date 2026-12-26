-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: Lab 5: Load the orders both ways > Step 3: Load with Auto Loader

%sql
SELECT count(*) FROM retail.bronze.orders;
DESCRIBE TABLE retail.bronze.orders;

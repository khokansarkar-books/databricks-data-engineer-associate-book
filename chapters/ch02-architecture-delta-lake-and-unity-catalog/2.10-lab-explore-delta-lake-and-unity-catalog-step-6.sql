-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Lab 2: Explore Delta Lake and Unity Catalog > Step 6: Restore the table

%sql
RESTORE TABLE retail.bronze.customers TO VERSION AS OF 0;
SELECT count(*) FROM retail.bronze.customers;
DESCRIBE HISTORY retail.bronze.customers;

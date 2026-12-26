-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Lab 2: Explore Delta Lake and Unity Catalog > Step 4: Make a mistake

%sql
DELETE FROM retail.bronze.customers WHERE region = 'West';
SELECT count(*) FROM retail.bronze.customers;

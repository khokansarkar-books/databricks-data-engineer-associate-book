-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Lab 2: Explore Delta Lake and Unity Catalog > Step 2: Load the customers file into a Delta table

%sql
CREATE OR REPLACE TABLE retail.bronze.customers AS
SELECT *, current_timestamp() AS _loaded_at
FROM read_files(
  '/Volumes/retail/bronze/landing/customers',
  format => 'csv',
  header => true
);

SELECT count(*) FROM retail.bronze.customers;

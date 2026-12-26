-- Chapter 4: Choosing an Ingestion Pattern
-- Section: Lab 4: Upload reference data and choose methods > Step 3: Create a table from the file

%sql
CREATE OR REPLACE TABLE retail.bronze.stores AS
SELECT * FROM read_files(
  '/Volumes/retail/bronze/landing/stores',
  format => 'csv',
  header => true
);

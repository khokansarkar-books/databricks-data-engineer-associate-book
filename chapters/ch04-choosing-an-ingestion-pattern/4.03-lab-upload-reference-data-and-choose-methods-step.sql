-- Chapter 4: Choosing an Ingestion Pattern
-- Section: Lab 4: Upload reference data and choose methods > Step 4: Check the table

%sql
SELECT region, count(*) AS stores
FROM retail.bronze.stores
GROUP BY region
ORDER BY region;

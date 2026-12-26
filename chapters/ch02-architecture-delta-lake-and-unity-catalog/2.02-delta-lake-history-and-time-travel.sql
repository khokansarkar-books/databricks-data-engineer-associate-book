-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Delta Lake > History and time travel

SELECT * FROM retail.bronze.customers VERSION AS OF 1;
SELECT * FROM retail.bronze.customers TIMESTAMP AS OF '2026-12-22';
SELECT * FROM retail.bronze.customers@v1;

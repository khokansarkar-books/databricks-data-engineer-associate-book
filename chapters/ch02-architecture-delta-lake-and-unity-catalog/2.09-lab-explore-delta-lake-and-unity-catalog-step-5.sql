-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Lab 2: Explore Delta Lake and Unity Catalog > Step 5: Read the history and travel back

%sql
SELECT count(*) FROM retail.bronze.customers VERSION AS OF 0;

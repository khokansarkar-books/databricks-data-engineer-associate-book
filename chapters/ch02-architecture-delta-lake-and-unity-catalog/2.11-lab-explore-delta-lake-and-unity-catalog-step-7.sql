-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Lab 2: Explore Delta Lake and Unity Catalog > Step 7: See schema enforcement

%sql
INSERT INTO retail.bronze.customers
SELECT 'C9999', 'Test Customer', 'test@example.com', 'North',
       current_timestamp(), 'Gold' AS loyalty_tier;

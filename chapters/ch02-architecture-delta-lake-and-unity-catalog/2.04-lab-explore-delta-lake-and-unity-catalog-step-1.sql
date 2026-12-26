-- Chapter 2: Architecture, Delta Lake and Unity Catalog
-- Section: Lab 2: Explore Delta Lake and Unity Catalog > Step 1: Add the silver and gold schemas

%sql
CREATE SCHEMA IF NOT EXISTS retail.silver;
CREATE SCHEMA IF NOT EXISTS retail.gold;
SHOW SCHEMAS IN retail;

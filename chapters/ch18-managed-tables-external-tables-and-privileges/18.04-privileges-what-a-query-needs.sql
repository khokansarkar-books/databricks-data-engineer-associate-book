-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Privileges > What a query needs

GRANT USE CATALOG ON CATALOG retail TO `analysts`;
GRANT USE SCHEMA ON SCHEMA retail.gold TO `analysts`;
GRANT SELECT ON TABLE retail.gold.daily_sales TO `analysts`;

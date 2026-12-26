-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Privileges > Revoking and checking

REVOKE SELECT ON SCHEMA retail.gold FROM `analysts`;
SHOW GRANTS ON SCHEMA retail.gold;
SHOW GRANTS `analysts` ON TABLE retail.gold.daily_sales;

-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part C: Read access for analysts (Free Edition)

GRANT USE CATALOG ON CATALOG retail TO `analysts`;
GRANT USE SCHEMA ON SCHEMA retail.gold TO `analysts`;
GRANT SELECT ON SCHEMA retail.gold TO `analysts`;

SHOW GRANTS `analysts` ON SCHEMA retail.gold;

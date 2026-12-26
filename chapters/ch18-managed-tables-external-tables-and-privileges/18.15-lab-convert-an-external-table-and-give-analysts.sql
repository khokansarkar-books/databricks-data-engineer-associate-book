-- Chapter 18: Managed Tables, External Tables and Privileges
-- Section: Lab 18: Convert an external table and give analysts read access > Part C: Read access for analysts (Free Edition)

REVOKE SELECT ON SCHEMA retail.gold FROM `analysts`;
SHOW GRANTS `analysts` ON SCHEMA retail.gold;

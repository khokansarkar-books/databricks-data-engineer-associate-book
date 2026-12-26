-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Attribute-based access control (ABAC) > Governed tags

ALTER TABLE retail.silver.customers
ALTER COLUMN email SET TAGS ('pii' = 'email');

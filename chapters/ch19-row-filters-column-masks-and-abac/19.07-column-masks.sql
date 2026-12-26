-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Column masks

ALTER TABLE retail.silver.customers
ALTER COLUMN email SET MASK retail.gold.email_by_region USING COLUMNS (region);

-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Row filters

ALTER TABLE retail.silver.customers
SET ROW FILTER retail.gold.region_filter ON (region);

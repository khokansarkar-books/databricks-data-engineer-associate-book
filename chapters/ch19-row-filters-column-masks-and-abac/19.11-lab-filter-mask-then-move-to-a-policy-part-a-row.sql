-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part A: Row filter (Free Edition)

CREATE FUNCTION retail.gold.region_filter(region STRING)
RETURN IF(is_account_group_member('all_regions'), true, region = 'East');

ALTER TABLE retail.silver.customers_secure
SET ROW FILTER retail.gold.region_filter ON (region);

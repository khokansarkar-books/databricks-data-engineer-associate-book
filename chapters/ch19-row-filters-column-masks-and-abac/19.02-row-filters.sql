-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Row filters

CREATE FUNCTION retail.gold.region_filter(region STRING)
RETURN IF(is_account_group_member('admins'), true, region = 'East');

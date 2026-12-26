-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace)

ALTER TABLE retail.silver.customers_secure
ALTER COLUMN email SET TAGS ('pii' = 'email');

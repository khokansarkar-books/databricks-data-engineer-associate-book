-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace)

DROP POLICY mask_pii_email ON SCHEMA retail.silver;
ALTER TABLE retail.silver.customers_secure DROP ROW FILTER;
DROP TABLE retail.silver.newsletter;
DROP TABLE retail.silver.customers_secure;
DROP FUNCTION retail.gold.region_filter;
DROP FUNCTION retail.gold.email_mask;
DROP FUNCTION retail.gold.mask_email;

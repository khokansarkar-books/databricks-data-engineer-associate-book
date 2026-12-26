-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace)

CREATE FUNCTION retail.gold.mask_email(email STRING)
RETURN concat('***@', split_part(email, '@', 2));

CREATE POLICY mask_pii_email
ON SCHEMA retail.silver
COLUMN MASK retail.gold.mask_email
TO `account users`
EXCEPT `support_leads`
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'email') AS e
ON COLUMN e;

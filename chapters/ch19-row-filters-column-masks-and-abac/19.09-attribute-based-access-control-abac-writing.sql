-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Attribute-based access control (ABAC) > Writing policies

CREATE FUNCTION retail.gold.mask_email(email STRING)
RETURN concat('***@', split_part(email, '@', 2));

CREATE POLICY mask_pii_email
ON SCHEMA retail.silver
COMMENT 'Mask email addresses for everyone except support leads'
COLUMN MASK retail.gold.mask_email
TO `account users`
EXCEPT `support_leads`
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'email') AS e
ON COLUMN e;

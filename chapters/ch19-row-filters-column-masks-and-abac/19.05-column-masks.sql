-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Column masks

CREATE FUNCTION retail.gold.email_mask(email STRING)
RETURN CASE
  WHEN is_account_group_member('support_leads') THEN email
  ELSE concat('***@', split_part(email, '@', 2))
END;

ALTER TABLE retail.silver.customers
ALTER COLUMN email SET MASK retail.gold.email_mask;

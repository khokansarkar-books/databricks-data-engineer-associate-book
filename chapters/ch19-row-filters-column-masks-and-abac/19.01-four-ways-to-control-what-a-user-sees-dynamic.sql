-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Four ways to control what a user sees > Dynamic views

CREATE VIEW retail.gold.customers_east AS
SELECT
  customer_id,
  CASE WHEN is_account_group_member('support_leads') THEN email
       ELSE '***' END AS email,
  region
FROM retail.silver.customers
WHERE region = 'East' OR is_account_group_member('admins');

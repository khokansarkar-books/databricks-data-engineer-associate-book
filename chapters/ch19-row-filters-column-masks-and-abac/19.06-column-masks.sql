-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Column masks

CREATE FUNCTION retail.gold.email_by_region(email STRING, region STRING)
RETURN IF(is_account_group_member(concat('support_', lower(region))), email, '***');

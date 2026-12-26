-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part B: Column mask (Free Edition)

SELECT customer_id, email FROM retail.silver.customers_secure LIMIT 5;

SELECT count_if(email LIKE '***@%') AS masked, count_if(email IS NULL) AS missing
FROM retail.silver.customers_secure;

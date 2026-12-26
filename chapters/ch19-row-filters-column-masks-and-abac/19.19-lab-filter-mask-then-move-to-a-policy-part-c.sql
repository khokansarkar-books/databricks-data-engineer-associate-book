-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace)

CREATE TABLE retail.silver.newsletter AS
SELECT customer_id, email FROM retail.silver.customers;

ALTER TABLE retail.silver.newsletter ALTER COLUMN email SET TAGS ('pii' = 'email');
SELECT email FROM retail.silver.newsletter LIMIT 5;

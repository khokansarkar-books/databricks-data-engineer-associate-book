-- Chapter 19: Row Filters, Column Masks and ABAC
-- Section: Lab 19: Filter, mask, then move to a policy > Part A: Row filter (Free Edition)

SELECT region, count(*) AS customers
FROM retail.silver.customers_secure
GROUP BY region;

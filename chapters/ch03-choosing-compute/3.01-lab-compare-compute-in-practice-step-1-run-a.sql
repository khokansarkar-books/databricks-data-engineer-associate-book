-- Chapter 3: Choosing Compute
-- Section: Lab 3: Compare compute in practice > Step 1: Run a query on serverless notebook compute

%sql
SELECT region, count(*) AS customers
FROM retail.bronze.customers
GROUP BY region
ORDER BY region;

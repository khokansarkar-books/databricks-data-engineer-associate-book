-- Chapter 8: From Bronze to Silver
-- Section: Lab 8: Build the silver customers and orders > Step 3: Build silver customers in SQL

%sql
CREATE OR REPLACE TABLE retail.silver.customers AS
SELECT customer_id,
       initcap(trim(name))                  AS customer_name,
       lower(nullif(trim(email), ''))       AS email,
       split(lower(trim(email)), '@')[1]    AS email_domain,
       trim(region)                         AS region,
       email IS NULL OR trim(email) = ''    AS email_missing
FROM retail.bronze.customers;

SELECT count(*)                       AS customers,
       count(email)                   AS with_email,
       sum(CAST(email_missing AS INT)) AS missing_email
FROM retail.silver.customers;

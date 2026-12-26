-- Chapter 8: From Bronze to Silver
-- Section: Cleaning strings > Splitting a column

SELECT split(email, '@')[1] AS email_domain FROM retail.bronze.customers;

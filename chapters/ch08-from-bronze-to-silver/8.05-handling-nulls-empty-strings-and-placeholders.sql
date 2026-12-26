-- Chapter 8: From Bronze to Silver
-- Section: Handling nulls > Empty strings and placeholders

SELECT nullif(trim(email), '') AS email FROM retail.bronze.customers;

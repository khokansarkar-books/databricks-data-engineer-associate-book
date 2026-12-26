-- Chapter 8: From Bronze to Silver
-- Section: Lab 8: Build the silver customers and orders > Step 2: See ANSI mode stop a bad cast

%sql
SELECT CAST(amount AS DECIMAL(10,2)) FROM retail.bronze.orders;

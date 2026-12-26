-- Chapter 5: Loading Files with COPY INTO and Auto Loader
-- Section: Lab 5: Load the orders both ways > Step 5: Watch Auto Loader evolve the schema

%sql
SELECT count(*) AS total, count(channel) AS with_channel
FROM retail.bronze.orders;

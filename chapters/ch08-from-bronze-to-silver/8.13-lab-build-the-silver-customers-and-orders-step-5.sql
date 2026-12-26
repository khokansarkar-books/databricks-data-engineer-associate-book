-- Chapter 8: From Bronze to Silver
-- Section: Lab 8: Build the silver customers and orders > Step 5: Check the result

%sql
SELECT count(*)                          AS rows,
       count(order_amount)               AS with_amount,
       sum(CAST(amount_missing AS INT))  AS amount_missing,
       min(order_date)                   AS first_day,
       max(order_date)                   AS last_day
FROM retail.silver.orders;

SELECT channel, count(*) AS orders FROM retail.silver.orders GROUP BY channel ORDER BY channel;

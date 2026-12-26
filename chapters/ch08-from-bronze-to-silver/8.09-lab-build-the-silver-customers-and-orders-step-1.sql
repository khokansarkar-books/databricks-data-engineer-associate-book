-- Chapter 8: From Bronze to Silver
-- Section: Lab 8: Build the silver customers and orders > Step 1: Profile the bronze orders

%sql
SELECT count(*)                                        AS total_rows,
       sum(CASE WHEN amount = 'N/A' THEN 1 ELSE 0 END) AS amount_na,
       count(channel)                                  AS with_channel,
       count(DISTINCT order_id)                        AS distinct_orders
FROM retail.bronze.orders;

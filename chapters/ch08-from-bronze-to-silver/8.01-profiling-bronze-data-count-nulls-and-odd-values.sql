-- Chapter 8: From Bronze to Silver
-- Section: Profiling bronze data > Count nulls and odd values per column

SELECT count(*)                                AS total_rows,
       count(amount)                           AS amount_present,
       sum(CASE WHEN amount = 'N/A' THEN 1 ELSE 0 END) AS amount_na,
       count(channel)                          AS channel_present,
       count(DISTINCT order_id)                AS distinct_orders
FROM retail.bronze.orders;

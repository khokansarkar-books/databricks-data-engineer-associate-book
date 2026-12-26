# Chapter 9: Joins, Deduplication and Aggregation
# Section: Aggregation > Grouping

(orders.join(customers, "customer_id")
    .groupBy("region")
    .agg(F.count("*").alias("orders"),
         F.countDistinct("customer_id").alias("customers"),
         F.sum("order_amount").alias("sales"),
         F.round(F.avg("order_amount"), 2).alias("avg_amount")))

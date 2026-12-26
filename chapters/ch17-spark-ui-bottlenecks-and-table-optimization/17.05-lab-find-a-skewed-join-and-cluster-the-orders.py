# Chapter 17: Spark UI Bottlenecks and Table Optimization
# Section: Lab 17: Find a skewed join and cluster the orders > Part A: Skew in the Spark UI (Full workspace)

spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")
spark.conf.set("spark.databricks.adaptive.autoBroadcastJoinThreshold", "-1")
spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "false")

(skewed.join(customers, "customer_id")
    .groupBy("region").agg(F.sum("order_amount").alias("sales"))
    .write.format("noop").mode("overwrite").save())

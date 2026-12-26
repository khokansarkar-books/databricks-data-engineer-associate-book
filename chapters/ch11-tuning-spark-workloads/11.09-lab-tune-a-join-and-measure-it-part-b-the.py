# Chapter 11: Tuning Spark Workloads
# Section: Lab 11: Tune a join and measure it > Part B: The broadcast threshold and memory (Full workspace)

spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")
spark.conf.set("spark.databricks.adaptive.autoBroadcastJoinThreshold", "-1")

big_orders.join(customers, "customer_id").explain()   # SortMergeJoin
run("broadcast off")

big_orders.join(F.broadcast(customers), "customer_id").explain()   # BroadcastHashJoin
run("broadcast hint")

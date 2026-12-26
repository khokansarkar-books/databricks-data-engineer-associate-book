# Chapter 11: Tuning Spark Workloads
# Section: Lab 11: Tune a join and measure it > Part B: The broadcast threshold and memory (Full workspace)

spark.conf.unset("spark.sql.autoBroadcastJoinThreshold")
spark.conf.unset("spark.databricks.adaptive.autoBroadcastJoinThreshold")

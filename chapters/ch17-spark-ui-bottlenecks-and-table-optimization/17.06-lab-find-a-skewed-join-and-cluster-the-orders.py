# Chapter 17: Spark UI Bottlenecks and Table Optimization
# Section: Lab 17: Find a skewed join and cluster the orders > Part A: Skew in the Spark UI (Full workspace)

spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")

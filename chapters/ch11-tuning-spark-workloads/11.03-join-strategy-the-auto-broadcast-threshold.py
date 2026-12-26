# Chapter 11: Tuning Spark Workloads
# Section: Join strategy: the auto-broadcast threshold

spark.conf.set("spark.sql.autoBroadcastJoinThreshold", str(50 * 1024 * 1024))  # 50 MB
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")                   # off

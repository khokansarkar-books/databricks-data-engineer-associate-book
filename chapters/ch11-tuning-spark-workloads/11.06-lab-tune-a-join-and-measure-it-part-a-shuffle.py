# Chapter 11: Tuning Spark Workloads
# Section: Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition)

print(spark.conf.get("spark.sql.shuffle.partitions"))  # auto on serverless
run("baseline, first run")
run("baseline, second run")

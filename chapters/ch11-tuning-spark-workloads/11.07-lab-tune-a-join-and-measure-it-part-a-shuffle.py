# Chapter 11: Tuning Spark Workloads
# Section: Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition)

for n in ["8", "200", "2000"]:
    spark.conf.set("spark.sql.shuffle.partitions", n)
    run(f"{n} shuffle partitions")

spark.conf.set("spark.sql.shuffle.partitions", "auto")

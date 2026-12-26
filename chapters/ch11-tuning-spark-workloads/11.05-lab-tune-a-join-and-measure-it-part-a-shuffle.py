# Chapter 11: Tuning Spark Workloads
# Section: Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition)

import time
from pyspark.sql import functions as F

customers = spark.table("retail.silver.customers").select("customer_id", "region")

big_orders = (spark.range(0, 20_000_000)
    .select(
        F.format_string("C%04d", (F.col("id") % 500) + 1).alias("customer_id"),
        (F.rand(seed=11) * 250).cast("decimal(10,2)").alias("order_amount")))

def run(label):
    start = time.time()
    (big_orders.join(customers, "customer_id")
        .groupBy("region")
        .agg(F.sum("order_amount").alias("sales"))
        .write.format("noop").mode("overwrite").save())
    print(f"{label}: {time.time() - start:.1f} s")

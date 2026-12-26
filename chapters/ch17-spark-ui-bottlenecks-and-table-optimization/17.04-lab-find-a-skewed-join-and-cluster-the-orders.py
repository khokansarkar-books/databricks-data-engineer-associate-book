# Chapter 17: Spark UI Bottlenecks and Table Optimization
# Section: Lab 17: Find a skewed join and cluster the orders > Part A: Skew in the Spark UI (Full workspace)

from pyspark.sql import functions as F

customers = spark.table("retail.silver.customers").select("customer_id", "region")

skewed = (spark.range(0, 20_000_000)
    .select(
        F.when(F.col("id") % 2 == 0, F.lit("C0001"))
         .otherwise(F.format_string("C%04d", (F.col("id") % 500) + 1))
         .alias("customer_id"),
        (F.rand(seed=17) * 250).cast("decimal(10,2)").alias("order_amount")))

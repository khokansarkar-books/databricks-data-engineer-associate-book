# Chapter 9: Joins, Deduplication and Aggregation
# Section: Lab 9: Deduplicate, join and aggregate > Step 6: Broadcast the customers

from pyspark.sql import functions as F

orders = spark.table("retail.silver.orders")
customers = spark.table("retail.silver.customers")

orders.join(F.broadcast(customers), "customer_id").explain()

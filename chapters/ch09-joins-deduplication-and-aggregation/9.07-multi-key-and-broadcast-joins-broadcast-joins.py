# Chapter 9: Joins, Deduplication and Aggregation
# Section: Multi-key and broadcast joins > Broadcast joins

from pyspark.sql import functions as F
orders.join(F.broadcast(customers), "customer_id")

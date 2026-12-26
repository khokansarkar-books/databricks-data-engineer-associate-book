# Chapter 9: Joins, Deduplication and Aggregation
# Section: Join types > In SQL and PySpark

orders.join(customers, on="customer_id", how="left")

# Chapter 7: Semi-Structured and Unstructured Data
# Section: Working with nested data > Arrays: index, size and explode

from pyspark.sql import functions as F

items = (events
    .select("event_id", F.explode_outer("items").alias("item"))
    .select("event_id", "item.product_id", "item.quantity"))

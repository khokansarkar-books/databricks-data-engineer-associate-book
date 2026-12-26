# Chapter 9: Joins, Deduplication and Aggregation
# Section: Deduplication > Keeping the latest record with a window

from pyspark.sql import Window, functions as F

w = Window.partitionBy("order_id").orderBy(F.desc("ordered_at"))
latest = (orders
    .withColumn("rn", F.row_number().over(w))
    .filter("rn = 1")
    .drop("rn"))

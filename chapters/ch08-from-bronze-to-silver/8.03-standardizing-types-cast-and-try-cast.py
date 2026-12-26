# Chapter 8: From Bronze to Silver
# Section: Standardizing types > cast and try\_cast

from pyspark.sql import functions as F

orders = (spark.table("retail.bronze.orders")
    .withColumn("quantity", F.col("quantity").cast("int"))
    .withColumn("order_amount", F.expr("try_cast(amount AS DECIMAL(10,2))")))

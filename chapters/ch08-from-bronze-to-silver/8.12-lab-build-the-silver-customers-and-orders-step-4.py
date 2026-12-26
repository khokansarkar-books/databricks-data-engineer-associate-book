# Chapter 8: From Bronze to Silver
# Section: Lab 8: Build the silver customers and orders > Step 4: Build silver orders in PySpark

from pyspark.sql import functions as F

bronze = spark.table("retail.bronze.orders")

silver = (bronze
    .filter(F.col("order_id").isNotNull())
    .withColumns({
        "order_id":       F.trim("order_id"),
        "customer_id":    F.upper(F.trim("customer_id")),
        "quantity":       F.expr("try_cast(quantity AS INT)"),
        "order_amount":   F.expr("try_cast(amount AS DECIMAL(10,2))"),
        "ordered_at":     F.expr("try_cast(ordered_at AS TIMESTAMP)"),
        "channel":        F.coalesce("channel", F.lit("unknown")),
    })
    .withColumn("order_date", F.to_date("ordered_at"))
    .withColumn("amount_missing", F.col("order_amount").isNull())
    .drop("amount", "_rescued_data"))

silver.write.mode("overwrite").option("overwriteSchema", "true") \
    .saveAsTable("retail.silver.orders")

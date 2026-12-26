# Chapter 12: Building Lakeflow Jobs
# Section: Lab 12: Orchestrate the retail pipeline > Step 1: Prepare four notebooks

from pyspark.sql import Window, functions as F

bronze = spark.table("retail.bronze.orders")

silver = (bronze
    .filter(F.col("order_id").isNotNull())
    .withColumns({
        "customer_id":  F.upper(F.trim("customer_id")),
        "quantity":     F.expr("try_cast(quantity AS INT)"),
        "order_amount": F.expr("try_cast(amount AS DECIMAL(10,2))"),
        "ordered_at":   F.expr("try_cast(ordered_at AS TIMESTAMP)"),
        "channel":      F.coalesce("channel", F.lit("unknown")),
    })
    .withColumn("order_date", F.to_date("ordered_at"))
    .withColumn("amount_missing", F.col("order_amount").isNull())
    .drop("amount", "_rescued_data"))

latest = Window.partitionBy("order_id").orderBy(F.desc("ordered_at"))
silver = silver.withColumn("rn", F.row_number().over(latest)).filter("rn = 1").drop("rn")

# Overwrite keeps the CHECK constraint added in Lab 10
silver.write.mode("overwrite").saveAsTable("retail.silver.orders")

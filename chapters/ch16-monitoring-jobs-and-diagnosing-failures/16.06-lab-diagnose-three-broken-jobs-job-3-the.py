# Chapter 16: Monitoring Jobs and Diagnosing Failures
# Section: Lab 16: Diagnose three broken jobs > Job 3: The overloaded driver

big = spark.range(0, 300_000_000).withColumnRenamed("id", "event_id")
big.write.mode("overwrite").saveAsTable("retail.bronze.event_export")
print(spark.table("retail.bronze.event_export").count())

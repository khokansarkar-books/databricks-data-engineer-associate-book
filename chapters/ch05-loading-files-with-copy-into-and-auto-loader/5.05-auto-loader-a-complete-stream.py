# Chapter 5: Loading Files with COPY INTO and Auto Loader
# Section: Auto Loader > A complete stream

base = "/Volumes/retail/bronze/landing"

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "csv")
    .option("header", "true")
    .option("cloudFiles.schemaLocation", f"{base}/_checkpoints/orders")
    .load(f"{base}/orders")
  .writeStream
    .option("checkpointLocation", f"{base}/_checkpoints/orders")
    .trigger(availableNow=True)
    .toTable("retail.bronze.orders"))

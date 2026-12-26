# Chapter 7: Semi-Structured and Unstructured Data
# Section: Lab 7: Flatten the clickstream events > Step 4: Try the VARIANT route (optional)

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("singleVariantColumn", "raw")
    .load(f"{base}/events")
  .writeStream
    .option("checkpointLocation", f"{base}/_checkpoints/events_variant")
    .trigger(availableNow=True)
    .toTable("retail.bronze.events_variant")
    .awaitTermination())

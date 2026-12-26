# Chapter 7: Semi-Structured and Unstructured Data
# Section: Lab 7: Flatten the clickstream events > Step 1: Load the events into bronze with typed structs

base = "/Volumes/retail/bronze/landing"

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.inferColumnTypes", "true")
    .option("cloudFiles.schemaLocation", f"{base}/_checkpoints/events")
    .load(f"{base}/events")
  .writeStream
    .option("checkpointLocation", f"{base}/_checkpoints/events")
    .trigger(availableNow=True)
    .toTable("retail.bronze.events")
    .awaitTermination())

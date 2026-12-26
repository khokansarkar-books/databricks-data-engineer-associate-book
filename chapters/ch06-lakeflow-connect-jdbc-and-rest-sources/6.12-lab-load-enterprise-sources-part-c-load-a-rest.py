# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Lab 6: Load enterprise sources > Part C: Load a REST feed (Free Edition)

base = "/Volumes/retail/bronze/landing"

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", f"{base}/_checkpoints/returns")
    .load(f"{base}/returns")
  .writeStream
    .option("checkpointLocation", f"{base}/_checkpoints/returns")
    .trigger(availableNow=True)
    .toTable("retail.bronze.returns")
    .awaitTermination())

display(spark.sql("SELECT count(*) AS returns, max(updated_at) AS watermark FROM retail.bronze.returns"))

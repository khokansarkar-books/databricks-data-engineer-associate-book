# Chapter 5: Loading Files with COPY INTO and Auto Loader
# Section: Lab 5: Load the orders both ways > Step 3: Load with Auto Loader

base = "/Volumes/retail/bronze/landing"

def load_orders():
    (spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.schemaLocation", f"{base}/_checkpoints/orders")
        .load(f"{base}/orders")
      .writeStream
        .option("checkpointLocation", f"{base}/_checkpoints/orders")
        .trigger(availableNow=True)
        .toTable("retail.bronze.orders")
        .awaitTermination())

load_orders()

# Databricks notebook source
# Lab 12, Step 1: the load_orders() Auto Loader cell from Lab 5, then a call to it.
# The catalog comes from the job parameter, so the same notebook serves dev and prod.

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")

base = f"/Volumes/{catalog}/bronze/landing"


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
        .toTable(f"{catalog}.bronze.orders")
        .awaitTermination())


load_orders()

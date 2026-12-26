# Databricks notebook source
# Lab 14, Step 5: count orders without a known customer and pass the count to later tasks.

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")

orphans = spark.sql(f"""
    SELECT count(*) FROM {catalog}.silver.orders o
    LEFT ANTI JOIN {catalog}.silver.customers c USING (customer_id)
""").first()[0]

dbutils.jobs.taskValues.set(key="orphan_count", value=orphans)
print(f"Orders without a known customer in {catalog}: {orphans}")

# Databricks notebook source
# Setup 1 of 3: the catalog, schemas and landing volume (Lab 1, Step 2, plus the silver and gold schemas).
# Run on serverless compute. If you cannot create a catalog, set the widget to one where you can create schemas.

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")

spark.sql(f"CREATE CATALOG IF NOT EXISTS {catalog}")
for schema in ["bronze", "silver", "gold"]:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.bronze.landing")

print(f"Ready: {catalog}.bronze, {catalog}.silver, {catalog}.gold and /Volumes/{catalog}/bronze/landing")

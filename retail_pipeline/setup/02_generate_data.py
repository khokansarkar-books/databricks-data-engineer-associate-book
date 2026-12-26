# Databricks notebook source
# Setup 2 of 3: write the sample files into the landing volume.
# Labs 1, 5 and 6 create these files step by step; this notebook writes them all at once.

from retail_data import write_all

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")
base = f"/Volumes/{catalog}/bronze/landing"

customers, orders, returns = write_all(base)
print(f"Wrote {customers} customers, {orders} unique orders over 8 days and {returns} returns to {base}")
# Expected: Wrote 500 customers, 1600 unique orders over 8 days and 45 returns to /Volumes/retail/bronze/landing

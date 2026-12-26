# Chapter 10: Gold Objects and Data Quality
# Section: Building gold objects > In a declarative pipeline

from pyspark import pipelines as dp

@dp.table
def returns_bronze():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/Volumes/retail/bronze/landing/returns"))

@dp.materialized_view
def returns_by_reason():
    return spark.read.table("returns_bronze").groupBy("reason").count()

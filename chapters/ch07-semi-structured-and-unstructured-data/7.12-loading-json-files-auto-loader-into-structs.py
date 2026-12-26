# Chapter 7: Semi-Structured and Unstructured Data
# Section: Loading JSON files > Auto Loader into structs

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.inferColumnTypes", "true")
    .option("cloudFiles.schemaLocation", checkpoint)
    .load(source))

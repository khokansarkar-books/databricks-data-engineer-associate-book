# Chapter 7: Semi-Structured and Unstructured Data
# Section: Loading JSON files > Auto Loader into a single VARIANT column

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("singleVariantColumn", "raw")
    .load(source))

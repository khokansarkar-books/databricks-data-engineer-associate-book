# Chapter 7: Semi-Structured and Unstructured Data
# Section: Lab 7: Flatten the clickstream events > Step 5: Catalog the raw files

files = (spark.read
    .format("binaryFile")
    .option("pathGlobFilter", "*.json")
    .load(f"{base}/events")
    .drop("content"))

files.write.mode("overwrite").saveAsTable("retail.bronze.event_files")
display(files)

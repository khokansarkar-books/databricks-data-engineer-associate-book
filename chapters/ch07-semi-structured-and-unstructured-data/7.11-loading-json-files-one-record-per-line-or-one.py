# Chapter 7: Semi-Structured and Unstructured Data
# Section: Loading JSON files > One record per line, or one document per file

spark.read.option("multiLine", "true").json(path)

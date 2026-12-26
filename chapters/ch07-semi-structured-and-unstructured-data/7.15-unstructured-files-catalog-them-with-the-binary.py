# Chapter 7: Semi-Structured and Unstructured Data
# Section: Unstructured files > Catalog them with the binary file format

invoices = (spark.read
    .format("binaryFile")
    .option("pathGlobFilter", "*.pdf")
    .option("recursiveFileLookup", "true")
    .load("/Volumes/retail/bronze/landing/invoices"))

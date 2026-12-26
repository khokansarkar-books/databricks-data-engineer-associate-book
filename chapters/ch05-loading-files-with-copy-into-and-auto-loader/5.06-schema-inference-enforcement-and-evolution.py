# Chapter 5: Loading Files with COPY INTO and Auto Loader
# Section: Schema inference, enforcement and evolution > Inference
# Fragment: options to add to a spark.read or spark.readStream chain.

.option("cloudFiles.inferColumnTypes", "true")
.option("cloudFiles.schemaHints", "ordered_at TIMESTAMP, quantity INT")

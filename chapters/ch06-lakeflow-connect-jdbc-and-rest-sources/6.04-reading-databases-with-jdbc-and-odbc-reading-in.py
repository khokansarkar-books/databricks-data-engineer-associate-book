# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Reading databases with JDBC and ODBC > Reading in parallel
# Fragment: options to add to a spark.read or spark.readStream chain.

.option("partitionColumn", "customer_key")
.option("lowerBound", "1")
.option("upperBound", "500000")
.option("numPartitions", "8")

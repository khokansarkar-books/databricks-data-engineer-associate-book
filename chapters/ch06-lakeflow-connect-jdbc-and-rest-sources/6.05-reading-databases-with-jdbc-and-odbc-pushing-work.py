# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Reading databases with JDBC and ODBC > Pushing work to the database
# Fragment: options to add to a spark.read or spark.readStream chain.

.option("dbtable", "(SELECT * FROM public.customers WHERE updated_at > '2026-01-01') AS t")

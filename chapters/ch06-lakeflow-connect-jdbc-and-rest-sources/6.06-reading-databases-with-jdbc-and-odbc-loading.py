# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Reading databases with JDBC and ODBC > Loading incrementally

last = spark.sql(
    "SELECT coalesce(max(updated_at), '1900-01-01') FROM retail.bronze.crm_customers"
).first()[0]

changes = (spark.read.format("jdbc")
    .option("url", url).option("user", user).option("password", password)
    .option("dbtable", f"(SELECT * FROM public.customers WHERE updated_at > '{last}') AS t")
    .load())

changes.createOrReplaceTempView("changes")
spark.sql("""
  MERGE INTO retail.bronze.crm_customers AS t
  USING changes AS s
  ON t.customer_key = s.customer_key
  WHEN MATCHED THEN UPDATE SET *
  WHEN NOT MATCHED THEN INSERT *
""")

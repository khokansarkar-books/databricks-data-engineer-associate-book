# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Reading databases with JDBC and ODBC > A basic read

user = dbutils.secrets.get("retail-sources", "crm-db-user")
password = dbutils.secrets.get("retail-sources", "crm-db-password")

customers = (spark.read
    .format("jdbc")
    .option("url", "jdbc:postgresql://crm-db.example.com:5432/crm")
    .option("dbtable", "public.customers")
    .option("user", user)
    .option("password", password)
    .load())

customers.write.mode("overwrite").saveAsTable("retail.bronze.crm_customers")

# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Lab 6: Load enterprise sources > Part B: Read a database over JDBC (Full workspace)
# Fragment: replace the <placeholders> or ... before running.

user = dbutils.secrets.get("retail-sources", "crm-db-user")
password = dbutils.secrets.get("retail-sources", "crm-db-password")
print(password)  # shows [REDACTED]

df = (spark.read.format("jdbc")
    .option("url", "<your JDBC URL>")
    .option("dbtable", "<your table>")
    .option("user", user)
    .option("password", password)
    .option("partitionColumn", "<a numeric key column>")
    .option("lowerBound", "<its minimum>")
    .option("upperBound", "<its maximum>")
    .option("numPartitions", "4")
    .load())

print(df.rdd.getNumPartitions())  # 4
df.write.mode("overwrite").saveAsTable("retail.bronze.crm_customers")

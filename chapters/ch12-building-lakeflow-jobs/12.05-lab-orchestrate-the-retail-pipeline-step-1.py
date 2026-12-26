# Chapter 12: Building Lakeflow Jobs
# Section: Lab 12: Orchestrate the retail pipeline > Step 1: Prepare four notebooks

orphans = spark.sql("""
    SELECT count(*) FROM retail.silver.orders o
    LEFT ANTI JOIN retail.silver.customers c USING (customer_id)
""").first()[0]

dbutils.jobs.taskValues.set(key="orphan_count", value=orphans)
print(f"Orders without a known customer: {orphans}")

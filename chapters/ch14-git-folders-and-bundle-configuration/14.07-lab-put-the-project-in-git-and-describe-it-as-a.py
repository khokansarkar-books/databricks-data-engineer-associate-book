# Chapter 14: Git Folders and Bundle Configuration
# Section: Lab 14: Put the project in Git and describe it as a bundle > Part A: Git folders

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")

orphans = spark.sql(f"""
    SELECT count(*) FROM {catalog}.silver.orders o
    LEFT ANTI JOIN {catalog}.silver.customers c USING (customer_id)
""").first()[0]

dbutils.jobs.taskValues.set(key="orphan_count", value=orphans)
print(f"Orders without a known customer in {catalog}: {orphans}")

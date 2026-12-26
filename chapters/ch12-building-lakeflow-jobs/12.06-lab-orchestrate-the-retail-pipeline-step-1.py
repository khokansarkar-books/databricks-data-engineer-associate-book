# Chapter 12: Building Lakeflow Jobs
# Section: Lab 12: Orchestrate the retail pipeline > Step 1: Prepare four notebooks

region = dbutils.widgets.get("region")

spark.sql(f"""
    CREATE OR REPLACE TABLE retail.gold.report_{region.lower()} AS
    SELECT order_date, orders, sales_amount
    FROM retail.gold.daily_sales
    WHERE region = '{region}'
""")

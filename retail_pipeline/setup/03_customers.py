# Databricks notebook source
# Setup 3 of 3: bronze customers (Lab 2, Step 2) and silver customers (Lab 8, Step 3).
# The job's validate task needs silver customers.

dbutils.widgets.text("catalog", "retail")
catalog = dbutils.widgets.get("catalog")

spark.sql(f"""
CREATE OR REPLACE TABLE {catalog}.bronze.customers AS
SELECT *, current_timestamp() AS _loaded_at
FROM read_files(
  '/Volumes/{catalog}/bronze/landing/customers',
  format => 'csv',
  header => true
)
""")

spark.sql(f"""
CREATE OR REPLACE TABLE {catalog}.silver.customers AS
SELECT customer_id,
       initcap(trim(name))                  AS customer_name,
       lower(nullif(trim(email), ''))       AS email,
       split(lower(trim(email)), '@')[1]    AS email_domain,
       trim(region)                         AS region,
       email IS NULL OR trim(email) = ''    AS email_missing
FROM {catalog}.bronze.customers
""")

display(spark.sql(f"""
SELECT count(*)                        AS customers,
       count(email)                    AS with_email,
       sum(CAST(email_missing AS INT)) AS missing_email
FROM {catalog}.silver.customers
"""))
# Expected: 500 customers, 490 with an email, 10 missing

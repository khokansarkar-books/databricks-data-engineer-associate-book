"""Runs the retail project locally with open-source Spark and checks the numbers the book prints.

Local differences from Databricks:
- The catalog is Spark's built-in `spark_catalog`, so tables are `spark_catalog.<schema>.<table>`.
- Auto Loader (`cloudFiles`) is not available, so bronze orders are loaded with an equivalent batch read
  of the same CSV files: every column a string, schemas merged by name.
- Tables are Parquet, not Delta. The checks here are about the data, not the table format.
"""
from decimal import Decimal

import pytest
from pyspark.sql import functions as F

from conftest import ROOT, run_notebook
import retail_data

JOBS = ROOT / "retail_pipeline" / "retail_jobs"
CATALOG = "spark_catalog"


@pytest.fixture(scope="module")
def landing(tmp_path_factory):
    base = tmp_path_factory.mktemp("landing")
    customers, orders, returns = retail_data.write_all(str(base))
    assert (customers, orders, returns) == (500, 1600, 45)
    return base


@pytest.fixture(scope="module")
def bronze(spark, landing):
    for schema in ["bronze", "silver", "gold"]:
        spark.sql(f"CREATE DATABASE IF NOT EXISTS {CATALOG}.{schema}")

    # Equivalent of the Auto Loader stream in ingest_orders: CSV, header, every column a string
    files = sorted((landing / "orders").glob("*.csv"))
    frames = [spark.read.option("header", "true").csv(str(f)) for f in files]
    orders = frames[0]
    for frame in frames[1:]:
        orders = orders.unionByName(frame, allowMissingColumns=True)
    orders.withColumn("_rescued_data", F.lit(None).cast("string")) \
        .write.mode("overwrite").saveAsTable(f"{CATALOG}.bronze.orders")

    # Lab 2, Step 2 (read_files with header), then Lab 8, Step 3
    spark.read.option("header", "true").csv(str(landing / "customers")) \
        .withColumn("_loaded_at", F.current_timestamp()) \
        .write.mode("overwrite").saveAsTable(f"{CATALOG}.bronze.customers")
    spark.sql(f"DROP TABLE IF EXISTS {CATALOG}.silver.customers")  # local Spark has no CREATE OR REPLACE here
    spark.sql(f"""
        CREATE TABLE {CATALOG}.silver.customers USING parquet AS
        SELECT customer_id,
               initcap(trim(name))                  AS customer_name,
               lower(nullif(trim(email), ''))       AS email,
               split(lower(trim(email)), '@')[1]    AS email_domain,
               trim(region)                         AS region,
               email IS NULL OR trim(email) = ''    AS email_missing
        FROM {CATALOG}.bronze.customers
    """)
    return spark


def test_bronze_orders_count(bronze):
    # Lab 5 prints 1,435 for seven days; the eighth day adds 200 (Lab 8 shows 1,635)
    assert bronze.table(f"{CATALOG}.bronze.orders").count() == 1635


def test_silver_customers(bronze):
    row = bronze.sql(f"""
        SELECT count(*) AS customers, count(email) AS with_email,
               sum(CAST(email_missing AS INT)) AS missing_email
        FROM {CATALOG}.silver.customers""").first()
    assert (row.customers, row.with_email, row.missing_email) == (500, 490, 10)


@pytest.fixture(scope="module")
def silver(bronze):
    run_notebook(JOBS / "build_silver.py", bronze, {"catalog": CATALOG})
    return bronze


def test_silver_orders_deduplicated(silver):
    df = silver.table(f"{CATALOG}.silver.orders")
    # Lab 9, Step 2: 1,600 after removing the 35 duplicates
    assert df.count() == 1600
    assert df.select("order_id").distinct().count() == 1600
    types = dict(df.dtypes)
    assert types["quantity"] == "int"
    assert types["order_amount"] == "decimal(10,2)"
    assert types["ordered_at"] == "timestamp"


def test_silver_channels_and_missing_amounts(silver):
    df = silver.table(f"{CATALOG}.silver.orders")
    channels = {r.channel: r["count"] for r in df.groupBy("channel").count().collect()}
    # Lab 8 prints app 68, store 67, web 65 and 1,435 unknown before deduplication;
    # the duplicates are all in days 1 to 7, so only "unknown" drops by 35
    assert channels == {"app": 68, "store": 67, "web": 65, "unknown": 1400}
    assert df.filter("amount_missing").count() == 14


def test_validate_sets_orphan_count(silver):
    dbutils = run_notebook(JOBS / "validate.py", silver, {"catalog": CATALOG})
    assert dbutils.task_values == {"orphan_count": 0}


def test_daily_sales_matches_lab_10(silver):
    rows = silver.sql(f"""
        WITH daily_sales AS (
            SELECT o.order_date, c.region, count(*) AS orders, sum(o.order_amount) AS sales_amount
            FROM {CATALOG}.silver.orders o
            JOIN {CATALOG}.silver.customers c USING (customer_id)
            GROUP BY o.order_date, c.region)
        SELECT order_date, sum(orders) AS orders, sum(sales_amount) AS sales_amount,
               count(*) AS regions
        FROM daily_sales GROUP BY order_date ORDER BY order_date""").collect()
    expected = ["66359.50", "71230.22", "66047.96", "65908.36", "77628.10", "65727.48", "65399.11", "74184.13"]
    assert [str(r.order_date) for r in rows] == [f"2026-01-0{d}" for d in range(1, 9)]
    assert [r.orders for r in rows] == [200] * 8
    assert [r.sales_amount for r in rows] == [Decimal(x) for x in expected]
    assert sum(r.regions for r in rows) == 32  # one row per region and day


def test_returns_by_reason(spark, landing):
    returns = spark.read.json(str(landing / "returns"))
    assert returns.count() == 45
    assert set(r.reason for r in returns.select("reason").distinct().collect()) <= {
        "damaged", "wrong item", "late", "changed mind"}

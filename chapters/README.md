# Chapter listings

Every code listing in the book, as printed, one file per listing. File names give the chapter and the listing's order
in that chapter (`5.3` is the third listing in Chapter 5), then the section it appears in. Each file starts with a
comment naming its chapter and section. Listings marked *fragment* contain placeholders such as `<your-workspace-url>`
or a `...` and need filling in before they run.

Review-question and answer snippets are not included. Corrections are in [ERRATA.md](../ERRATA.md); the files here stay as printed.


## Chapter 1: The Exam, Your Plan and Your Workspace

| Listing | Section | Language |
| --- | --- | --- |
| [1.01](ch01-the-exam-your-plan-and-your-workspace/1.01-lab-set-up-your-workspace-step-2-create-a-home.sql) | Lab 1: Set up your workspace > Step 2: Create a home for the data | sql |
| [1.02](ch01-the-exam-your-plan-and-your-workspace/1.02-lab-set-up-your-workspace-step-3-generate-the.py) | Lab 1: Set up your workspace > Step 3: Generate the dataset | python |
| [1.03](ch01-the-exam-your-plan-and-your-workspace/1.03-lab-set-up-your-workspace-step-4-check-the-files.sql) | Lab 1: Set up your workspace > Step 4: Check the files | sql |

## Chapter 2: Architecture, Delta Lake and Unity Catalog

| Listing | Section | Language |
| --- | --- | --- |
| [2.01](ch02-architecture-delta-lake-and-unity-catalog/2.01-delta-lake-history-and-time-travel.sql) | Delta Lake > History and time travel | sql |
| [2.02](ch02-architecture-delta-lake-and-unity-catalog/2.02-delta-lake-history-and-time-travel.sql) | Delta Lake > History and time travel | sql |
| [2.03](ch02-architecture-delta-lake-and-unity-catalog/2.03-delta-lake-history-and-time-travel.sql) | Delta Lake > History and time travel | sql |
| [2.04](ch02-architecture-delta-lake-and-unity-catalog/2.04-lab-explore-delta-lake-and-unity-catalog-step-1.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 1: Add the silver and gold schemas | sql |
| [2.05](ch02-architecture-delta-lake-and-unity-catalog/2.05-lab-explore-delta-lake-and-unity-catalog-step-2.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 2: Load the customers file into a Delta table | sql |
| [2.06](ch02-architecture-delta-lake-and-unity-catalog/2.06-lab-explore-delta-lake-and-unity-catalog-step-3.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 3: Look inside the table | sql |
| [2.07](ch02-architecture-delta-lake-and-unity-catalog/2.07-lab-explore-delta-lake-and-unity-catalog-step-4.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 4: Make a mistake | sql |
| [2.08](ch02-architecture-delta-lake-and-unity-catalog/2.08-lab-explore-delta-lake-and-unity-catalog-step-5.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 5: Read the history and travel back | sql |
| [2.09](ch02-architecture-delta-lake-and-unity-catalog/2.09-lab-explore-delta-lake-and-unity-catalog-step-5.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 5: Read the history and travel back | sql |
| [2.10](ch02-architecture-delta-lake-and-unity-catalog/2.10-lab-explore-delta-lake-and-unity-catalog-step-6.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 6: Restore the table | sql |
| [2.11](ch02-architecture-delta-lake-and-unity-catalog/2.11-lab-explore-delta-lake-and-unity-catalog-step-7.sql) | Lab 2: Explore Delta Lake and Unity Catalog > Step 7: See schema enforcement | sql |

## Chapter 3: Choosing Compute

| Listing | Section | Language |
| --- | --- | --- |
| [3.01](ch03-choosing-compute/3.01-lab-compare-compute-in-practice-step-1-run-a.sql) | Lab 3: Compare compute in practice > Step 1: Run a query on serverless notebook compute | sql |
| [3.02](ch03-choosing-compute/3.02-lab-compare-compute-in-practice-step-3-meet-a.py) | Lab 3: Compare compute in practice > Step 3: Meet a serverless limit | python |
| [3.03](ch03-choosing-compute/3.03-lab-compare-compute-in-practice-step-3-meet-a.py) | Lab 3: Compare compute in practice > Step 3: Meet a serverless limit | python |

## Chapter 4: Choosing an Ingestion Pattern

| Listing | Section | Language |
| --- | --- | --- |
| [4.01](ch04-choosing-an-ingestion-pattern/4.01-lab-upload-reference-data-and-choose-methods-step.csv) | Lab 4: Upload reference data and choose methods > Step 1: Create the file | csv |
| [4.02](ch04-choosing-an-ingestion-pattern/4.02-lab-upload-reference-data-and-choose-methods-step.sql) | Lab 4: Upload reference data and choose methods > Step 3: Create a table from the file | sql |
| [4.03](ch04-choosing-an-ingestion-pattern/4.03-lab-upload-reference-data-and-choose-methods-step.sql) | Lab 4: Upload reference data and choose methods > Step 4: Check the table | sql |

## Chapter 5: Loading Files with COPY INTO and Auto Loader

| Listing | Section | Language |
| --- | --- | --- |
| [5.01](ch05-loading-files-with-copy-into-and-auto-loader/5.01-copy-into-the-basic-form.sql) | COPY INTO > The basic form | sql |
| [5.02](ch05-loading-files-with-copy-into-and-auto-loader/5.02-copy-into-the-basic-form.sql) | COPY INTO > The basic form | sql |
| [5.03](ch05-loading-files-with-copy-into-and-auto-loader/5.03-copy-into-schema-changes.sql) | COPY INTO > Schema changes | sql |
| [5.04](ch05-loading-files-with-copy-into-and-auto-loader/5.04-copy-into-checking-before-loading.sql) | COPY INTO > Checking before loading | sql |
| [5.05](ch05-loading-files-with-copy-into-and-auto-loader/5.05-auto-loader-a-complete-stream.py) | Auto Loader > A complete stream | python |
| [5.06](ch05-loading-files-with-copy-into-and-auto-loader/5.06-schema-inference-enforcement-and-evolution.py) | Schema inference, enforcement and evolution > Inference | python (fragment) |
| [5.07](ch05-loading-files-with-copy-into-and-auto-loader/5.07-file-detection-directory-listing-and-file.py) | File detection: directory listing and file notification | python (fragment) |
| [5.08](ch05-loading-files-with-copy-into-and-auto-loader/5.08-the-sql-route-streaming-tables.sql) | The SQL route: streaming tables | sql |
| [5.09](ch05-loading-files-with-copy-into-and-auto-loader/5.09-lab-load-the-orders-both-ways-step-1-load-with.sql) | Lab 5: Load the orders both ways > Step 1: Load with COPY INTO | sql |
| [5.10](ch05-loading-files-with-copy-into-and-auto-loader/5.10-lab-load-the-orders-both-ways-step-3-load-with.py) | Lab 5: Load the orders both ways > Step 3: Load with Auto Loader | python |
| [5.11](ch05-loading-files-with-copy-into-and-auto-loader/5.11-lab-load-the-orders-both-ways-step-3-load-with.sql) | Lab 5: Load the orders both ways > Step 3: Load with Auto Loader | sql |
| [5.12](ch05-loading-files-with-copy-into-and-auto-loader/5.12-lab-load-the-orders-both-ways-step-4-a-new-file.py) | Lab 5: Load the orders both ways > Step 4: A new file arrives with a new column | python |
| [5.13](ch05-loading-files-with-copy-into-and-auto-loader/5.13-lab-load-the-orders-both-ways-step-5-watch-auto.sql) | Lab 5: Load the orders both ways > Step 5: Watch Auto Loader evolve the schema | sql |
| [5.14](ch05-loading-files-with-copy-into-and-auto-loader/5.14-lab-load-the-orders-both-ways-step-7-look-at-the.py) | Lab 5: Load the orders both ways > Step 7: Look at the schema history | python |

## Chapter 6: Lakeflow Connect, JDBC and REST Sources

| Listing | Section | Language |
| --- | --- | --- |
| [6.01](ch06-lakeflow-connect-jdbc-and-rest-sources/6.01-keeping-credentials-out-of-code-secret-scopes.sh) | Keeping credentials out of code > Secret scopes | bash |
| [6.02](ch06-lakeflow-connect-jdbc-and-rest-sources/6.02-keeping-credentials-out-of-code-secret-scopes.py) | Keeping credentials out of code > Secret scopes | python |
| [6.03](ch06-lakeflow-connect-jdbc-and-rest-sources/6.03-reading-databases-with-jdbc-and-odbc-a-basic-read.py) | Reading databases with JDBC and ODBC > A basic read | python |
| [6.04](ch06-lakeflow-connect-jdbc-and-rest-sources/6.04-reading-databases-with-jdbc-and-odbc-reading-in.py) | Reading databases with JDBC and ODBC > Reading in parallel | python (fragment) |
| [6.05](ch06-lakeflow-connect-jdbc-and-rest-sources/6.05-reading-databases-with-jdbc-and-odbc-pushing-work.py) | Reading databases with JDBC and ODBC > Pushing work to the database | python (fragment) |
| [6.06](ch06-lakeflow-connect-jdbc-and-rest-sources/6.06-reading-databases-with-jdbc-and-odbc-loading.py) | Reading databases with JDBC and ODBC > Loading incrementally | python |
| [6.07](ch06-lakeflow-connect-jdbc-and-rest-sources/6.07-calling-rest-apis-from-a-notebook-a-paginated.py) | Calling REST APIs from a notebook > A paginated fetch | python |
| [6.08](ch06-lakeflow-connect-jdbc-and-rest-sources/6.08-lab-load-enterprise-sources-part-b-read-a.sh) | Lab 6: Load enterprise sources > Part B: Read a database over JDBC (Full workspace) | bash |
| [6.09](ch06-lakeflow-connect-jdbc-and-rest-sources/6.09-lab-load-enterprise-sources-part-b-read-a.py) | Lab 6: Load enterprise sources > Part B: Read a database over JDBC (Full workspace) | python (fragment) |
| [6.10](ch06-lakeflow-connect-jdbc-and-rest-sources/6.10-lab-load-enterprise-sources-part-c-load-a-rest.py) | Lab 6: Load enterprise sources > Part C: Load a REST feed (Free Edition) | python (fragment) |
| [6.11](ch06-lakeflow-connect-jdbc-and-rest-sources/6.11-lab-load-enterprise-sources-part-c-load-a-rest.py) | Lab 6: Load enterprise sources > Part C: Load a REST feed (Free Edition) | python |
| [6.12](ch06-lakeflow-connect-jdbc-and-rest-sources/6.12-lab-load-enterprise-sources-part-c-load-a-rest.py) | Lab 6: Load enterprise sources > Part C: Load a REST feed (Free Edition) | python |

## Chapter 7: Semi-Structured and Unstructured Data

| Listing | Section | Language |
| --- | --- | --- |
| [7.01](ch07-semi-structured-and-unstructured-data/7.01-three-ways-to-store-json.json) | Three ways to store JSON | json |
| [7.02](ch07-semi-structured-and-unstructured-data/7.02-three-ways-to-store-json-variant.sql) | Three ways to store JSON > VARIANT | sql |
| [7.03](ch07-semi-structured-and-unstructured-data/7.03-working-with-nested-data-structs-dot-notation.sql) | Working with nested data > Structs: dot notation | sql |
| [7.04](ch07-semi-structured-and-unstructured-data/7.04-working-with-nested-data-arrays-index-size-and.sql) | Working with nested data > Arrays: index, size and explode | sql |
| [7.05](ch07-semi-structured-and-unstructured-data/7.05-working-with-nested-data-arrays-index-size-and.sql) | Working with nested data > Arrays: index, size and explode | sql |
| [7.06](ch07-semi-structured-and-unstructured-data/7.06-working-with-nested-data-arrays-index-size-and.py) | Working with nested data > Arrays: index, size and explode | python |
| [7.07](ch07-semi-structured-and-unstructured-data/7.07-working-with-nested-data-maps-keys-and-values.sql) | Working with nested data > Maps: keys and values | sql |
| [7.08](ch07-semi-structured-and-unstructured-data/7.08-working-with-nested-data-json-strings-path-syntax.sql) | Working with nested data > JSON strings: path syntax and from\_json | sql |
| [7.09](ch07-semi-structured-and-unstructured-data/7.09-working-with-nested-data-json-strings-path-syntax.sql) | Working with nested data > JSON strings: path syntax and from\_json | sql |
| [7.10](ch07-semi-structured-and-unstructured-data/7.10-working-with-nested-data-variant-the-same-path.sql) | Working with nested data > VARIANT: the same path syntax, then cast | sql |
| [7.11](ch07-semi-structured-and-unstructured-data/7.11-loading-json-files-one-record-per-line-or-one.py) | Loading JSON files > One record per line, or one document per file | python |
| [7.12](ch07-semi-structured-and-unstructured-data/7.12-loading-json-files-auto-loader-into-structs.py) | Loading JSON files > Auto Loader into structs | python |
| [7.13](ch07-semi-structured-and-unstructured-data/7.13-loading-json-files-auto-loader-into-a-single.py) | Loading JSON files > Auto Loader into a single VARIANT column | python |
| [7.14](ch07-semi-structured-and-unstructured-data/7.14-loading-json-files-read-files-for-exploration.sql) | Loading JSON files > read\_files for exploration | sql |
| [7.15](ch07-semi-structured-and-unstructured-data/7.15-unstructured-files-catalog-them-with-the-binary.py) | Unstructured files > Catalog them with the binary file format | python |
| [7.16](ch07-semi-structured-and-unstructured-data/7.16-lab-flatten-the-clickstream-events-step-1-load.py) | Lab 7: Flatten the clickstream events > Step 1: Load the events into bronze with typed structs | python |
| [7.17](ch07-semi-structured-and-unstructured-data/7.17-lab-flatten-the-clickstream-events-step-1-load.sql) | Lab 7: Flatten the clickstream events > Step 1: Load the events into bronze with typed structs | sql |
| [7.18](ch07-semi-structured-and-unstructured-data/7.18-lab-flatten-the-clickstream-events-step-2-compare.sql) | Lab 7: Flatten the clickstream events > Step 2: Compare explode and explode\_outer | sql |
| [7.19](ch07-semi-structured-and-unstructured-data/7.19-lab-flatten-the-clickstream-events-step-3-build.sql) | Lab 7: Flatten the clickstream events > Step 3: Build the silver event items table | sql |
| [7.20](ch07-semi-structured-and-unstructured-data/7.20-lab-flatten-the-clickstream-events-step-4-try-the.py) | Lab 7: Flatten the clickstream events > Step 4: Try the VARIANT route (optional) | python |
| [7.21](ch07-semi-structured-and-unstructured-data/7.21-lab-flatten-the-clickstream-events-step-4-try-the.sql) | Lab 7: Flatten the clickstream events > Step 4: Try the VARIANT route (optional) | sql |
| [7.22](ch07-semi-structured-and-unstructured-data/7.22-lab-flatten-the-clickstream-events-step-5-catalog.py) | Lab 7: Flatten the clickstream events > Step 5: Catalog the raw files | python |

## Chapter 8: From Bronze to Silver

| Listing | Section | Language |
| --- | --- | --- |
| [8.01](ch08-from-bronze-to-silver/8.01-profiling-bronze-data-count-nulls-and-odd-values.sql) | Profiling bronze data > Count nulls and odd values per column | sql |
| [8.02](ch08-from-bronze-to-silver/8.02-profiling-bronze-data-summarize-a-dataframe.py) | Profiling bronze data > Summarize a DataFrame | python |
| [8.03](ch08-from-bronze-to-silver/8.03-standardizing-types-cast-and-try-cast.py) | Standardizing types > cast and try\_cast | python |
| [8.04](ch08-from-bronze-to-silver/8.04-standardizing-types-dates-and-timestamps.sql) | Standardizing types > Dates and timestamps | sql |
| [8.05](ch08-from-bronze-to-silver/8.05-handling-nulls-empty-strings-and-placeholders.sql) | Handling nulls > Empty strings and placeholders | sql |
| [8.06](ch08-from-bronze-to-silver/8.06-cleaning-strings-splitting-a-column.sql) | Cleaning strings > Splitting a column | sql |
| [8.07](ch08-from-bronze-to-silver/8.07-cleaning-strings-splitting-a-column.py) | Cleaning strings > Splitting a column | python |
| [8.08](ch08-from-bronze-to-silver/8.08-shaping-columns-rows-and-tables-changing-a-table.sql) | Shaping columns, rows and tables > Changing a table’s structure | sql |
| [8.09](ch08-from-bronze-to-silver/8.09-lab-build-the-silver-customers-and-orders-step-1.sql) | Lab 8: Build the silver customers and orders > Step 1: Profile the bronze orders | sql |
| [8.10](ch08-from-bronze-to-silver/8.10-lab-build-the-silver-customers-and-orders-step-2.sql) | Lab 8: Build the silver customers and orders > Step 2: See ANSI mode stop a bad cast | sql |
| [8.11](ch08-from-bronze-to-silver/8.11-lab-build-the-silver-customers-and-orders-step-3.sql) | Lab 8: Build the silver customers and orders > Step 3: Build silver customers in SQL | sql |
| [8.12](ch08-from-bronze-to-silver/8.12-lab-build-the-silver-customers-and-orders-step-4.py) | Lab 8: Build the silver customers and orders > Step 4: Build silver orders in PySpark | python |
| [8.13](ch08-from-bronze-to-silver/8.13-lab-build-the-silver-customers-and-orders-step-5.sql) | Lab 8: Build the silver customers and orders > Step 5: Check the result | sql |

## Chapter 9: Joins, Deduplication and Aggregation

| Listing | Section | Language |
| --- | --- | --- |
| [9.01](ch09-joins-deduplication-and-aggregation/9.01-join-types-in-sql-and-pyspark.sql) | Join types > In SQL and PySpark | sql |
| [9.02](ch09-joins-deduplication-and-aggregation/9.02-join-types-in-sql-and-pyspark.py) | Join types > In SQL and PySpark | python |
| [9.03](ch09-joins-deduplication-and-aggregation/9.03-join-types-semi-and-anti-joins.sql) | Join types > Semi and anti joins | sql |
| [9.04](ch09-joins-deduplication-and-aggregation/9.04-join-types-when-a-join-multiplies-rows.sql) | Join types > When a join multiplies rows | sql |
| [9.05](ch09-joins-deduplication-and-aggregation/9.05-multi-key-and-broadcast-joins-joining-on-several.sql) | Multi-key and broadcast joins > Joining on several columns | sql |
| [9.06](ch09-joins-deduplication-and-aggregation/9.06-multi-key-and-broadcast-joins-joining-on-several.py) | Multi-key and broadcast joins > Joining on several columns | python |
| [9.07](ch09-joins-deduplication-and-aggregation/9.07-multi-key-and-broadcast-joins-broadcast-joins.py) | Multi-key and broadcast joins > Broadcast joins | python |
| [9.08](ch09-joins-deduplication-and-aggregation/9.08-multi-key-and-broadcast-joins-broadcast-joins.sql) | Multi-key and broadcast joins > Broadcast joins | sql |
| [9.09](ch09-joins-deduplication-and-aggregation/9.09-stacking-rows-unions.py) | Stacking rows: unions | python |
| [9.10](ch09-joins-deduplication-and-aggregation/9.10-deduplication-keeping-the-latest-record-with-a.sql) | Deduplication > Keeping the latest record with a window | sql |
| [9.11](ch09-joins-deduplication-and-aggregation/9.11-deduplication-keeping-the-latest-record-with-a.py) | Deduplication > Keeping the latest record with a window | python |
| [9.12](ch09-joins-deduplication-and-aggregation/9.12-aggregation-grouping.sql) | Aggregation > Grouping | sql |
| [9.13](ch09-joins-deduplication-and-aggregation/9.13-aggregation-grouping.py) | Aggregation > Grouping | python |
| [9.14](ch09-joins-deduplication-and-aggregation/9.14-aggregation-exact-or-approximate-distinct-counts.sql) | Aggregation > Exact or approximate distinct counts | sql |
| [9.15](ch09-joins-deduplication-and-aggregation/9.15-aggregation-summary-and-describe.py) | Aggregation > summary and describe | python |
| [9.16](ch09-joins-deduplication-and-aggregation/9.16-lab-deduplicate-join-and-aggregate-step-1-measure.sql) | Lab 9: Deduplicate, join and aggregate > Step 1: Measure the duplicates | sql |
| [9.17](ch09-joins-deduplication-and-aggregation/9.17-lab-deduplicate-join-and-aggregate-step-2.sql) | Lab 9: Deduplicate, join and aggregate > Step 2: Deduplicate silver orders | sql |
| [9.18](ch09-joins-deduplication-and-aggregation/9.18-lab-deduplicate-join-and-aggregate-step-3-compare.sql) | Lab 9: Deduplicate, join and aggregate > Step 3: Compare join types | sql |
| [9.19](ch09-joins-deduplication-and-aggregation/9.19-lab-deduplicate-join-and-aggregate-step-4-see-a.sql) | Lab 9: Deduplicate, join and aggregate > Step 4: See a multi-key join multiply rows | sql |
| [9.20](ch09-joins-deduplication-and-aggregation/9.20-lab-deduplicate-join-and-aggregate-step-5-union.sql) | Lab 9: Deduplicate, join and aggregate > Step 5: Union and union all | sql |
| [9.21](ch09-joins-deduplication-and-aggregation/9.21-lab-deduplicate-join-and-aggregate-step-6.py) | Lab 9: Deduplicate, join and aggregate > Step 6: Broadcast the customers | python |
| [9.22](ch09-joins-deduplication-and-aggregation/9.22-lab-deduplicate-join-and-aggregate-step-7.sql) | Lab 9: Deduplicate, join and aggregate > Step 7: Aggregate sales by region | sql |
| [9.23](ch09-joins-deduplication-and-aggregation/9.23-lab-deduplicate-join-and-aggregate-step-8-build-a.sql) | Lab 9: Deduplicate, join and aggregate > Step 8: Build a complete grid with a cross join | sql |

## Chapter 10: Gold Objects and Data Quality

| Listing | Section | Language |
| --- | --- | --- |
| [10.01](ch10-gold-objects-and-data-quality/10.01-building-gold-objects-in-databricks-sql.sql) | Building gold objects > In Databricks SQL | sql |
| [10.02](ch10-gold-objects-and-data-quality/10.02-building-gold-objects-in-databricks-sql.sql) | Building gold objects > In Databricks SQL | sql |
| [10.03](ch10-gold-objects-and-data-quality/10.03-building-gold-objects-in-a-declarative-pipeline.sql) | Building gold objects > In a declarative pipeline | sql |
| [10.04](ch10-gold-objects-and-data-quality/10.04-building-gold-objects-in-a-declarative-pipeline.py) | Building gold objects > In a declarative pipeline | python |
| [10.05](ch10-gold-objects-and-data-quality/10.05-data-quality-expectations.sql) | Data quality > Expectations | sql |
| [10.06](ch10-gold-objects-and-data-quality/10.06-data-quality-expectations.py) | Data quality > Expectations | python |
| [10.07](ch10-gold-objects-and-data-quality/10.07-data-quality-delta-constraints.sql) | Data quality > Delta constraints | sql |
| [10.08](ch10-gold-objects-and-data-quality/10.08-data-quality-validation-queries.sql) | Data quality > Validation queries | sql |
| [10.09](ch10-gold-objects-and-data-quality/10.09-lab-publish-daily-sales-and-check-quality-part-a.sql) | Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL | sql |
| [10.10](ch10-gold-objects-and-data-quality/10.10-lab-publish-daily-sales-and-check-quality-part-a.sql) | Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL | sql |
| [10.11](ch10-gold-objects-and-data-quality/10.11-lab-publish-daily-sales-and-check-quality-part-a.sql) | Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL | sql |
| [10.12](ch10-gold-objects-and-data-quality/10.12-lab-publish-daily-sales-and-check-quality-part-a.sql) | Lab 10: Publish daily sales and check quality > Part A: Gold objects in Databricks SQL | sql |
| [10.13](ch10-gold-objects-and-data-quality/10.13-lab-publish-daily-sales-and-check-quality-part-b.sql) | Lab 10: Publish daily sales and check quality > Part B: A pipeline with three expectations | sql |

## Chapter 11: Tuning Spark Workloads

| Listing | Section | Language |
| --- | --- | --- |
| [11.01](ch11-tuning-spark-workloads/11.01-partitions-and-parallelism-shuffle-partitions.py) | Partitions and parallelism > Shuffle partitions | python |
| [11.02](ch11-tuning-spark-workloads/11.02-partitions-and-parallelism-shuffle-partitions.sql) | Partitions and parallelism > Shuffle partitions | sql |
| [11.03](ch11-tuning-spark-workloads/11.03-join-strategy-the-auto-broadcast-threshold.py) | Join strategy: the auto-broadcast threshold | python |
| [11.04](ch11-tuning-spark-workloads/11.04-measure-change-one-thing-measure-again.py) | Measure, change one thing, measure again | python |
| [11.05](ch11-tuning-spark-workloads/11.05-lab-tune-a-join-and-measure-it-part-a-shuffle.py) | Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition) | python |
| [11.06](ch11-tuning-spark-workloads/11.06-lab-tune-a-join-and-measure-it-part-a-shuffle.py) | Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition) | python |
| [11.07](ch11-tuning-spark-workloads/11.07-lab-tune-a-join-and-measure-it-part-a-shuffle.py) | Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition) | python |
| [11.08](ch11-tuning-spark-workloads/11.08-lab-tune-a-join-and-measure-it-part-a-shuffle.py) | Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition) | python |
| [11.09](ch11-tuning-spark-workloads/11.09-lab-tune-a-join-and-measure-it-part-b-the.py) | Lab 11: Tune a join and measure it > Part B: The broadcast threshold and memory (Full workspace) | python |
| [11.10](ch11-tuning-spark-workloads/11.10-lab-tune-a-join-and-measure-it-part-b-the.py) | Lab 11: Tune a join and measure it > Part B: The broadcast threshold and memory (Full workspace) | python |
| [11.11](ch11-tuning-spark-workloads/11.11-lab-tune-a-join-and-measure-it-part-b-the.py) | Lab 11: Tune a join and measure it > Part B: The broadcast threshold and memory (Full workspace) | python |

## Chapter 12: Building Lakeflow Jobs

| Listing | Section | Language |
| --- | --- | --- |
| [12.01](ch12-building-lakeflow-jobs/12.01-passing-information-between-tasks-job-parameters.py) | Passing information between tasks > Job parameters | python |
| [12.02](ch12-building-lakeflow-jobs/12.02-passing-information-between-tasks-task-values.py) | Passing information between tasks > Task values | python |
| [12.03](ch12-building-lakeflow-jobs/12.03-passing-information-between-tasks-task-values.py) | Passing information between tasks > Task values | python |
| [12.04](ch12-building-lakeflow-jobs/12.04-lab-orchestrate-the-retail-pipeline-step-1.py) | Lab 12: Orchestrate the retail pipeline > Step 1: Prepare four notebooks | python |
| [12.05](ch12-building-lakeflow-jobs/12.05-lab-orchestrate-the-retail-pipeline-step-1.py) | Lab 12: Orchestrate the retail pipeline > Step 1: Prepare four notebooks | python |
| [12.06](ch12-building-lakeflow-jobs/12.06-lab-orchestrate-the-retail-pipeline-step-1.py) | Lab 12: Orchestrate the retail pipeline > Step 1: Prepare four notebooks | python |
| [12.07](ch12-building-lakeflow-jobs/12.07-lab-orchestrate-the-retail-pipeline-step-5-run-it.sql) | Lab 12: Orchestrate the retail pipeline > Step 5: Run it and read the result | sql |

## Chapter 13: Schedules and Triggers

| Listing | Section | Language |
| --- | --- | --- |
| [13.01](ch13-schedules-and-triggers/13.01-lab-trigger-the-retail-job-on-data-step-3-deliver.py) | Lab 13: Trigger the retail job on data > Step 3: Deliver a new day of orders | python |
| [13.02](ch13-schedules-and-triggers/13.02-lab-trigger-the-retail-job-on-data-step-4-watch.sql) | Lab 13: Trigger the retail job on data > Step 4: Watch the trigger fire | sql |

## Chapter 14: Git Folders and Bundle Configuration

| Listing | Section | Language |
| --- | --- | --- |
| [14.01](ch14-git-folders-and-bundle-configuration/14.01-declarative-automation-bundles-the-structure-of-a.txt) | Declarative Automation Bundles > The structure of a bundle | text |
| [14.02](ch14-git-folders-and-bundle-configuration/14.02-declarative-automation-bundles-the-structure-of-a.yml) | Declarative Automation Bundles > The structure of a bundle | yaml |
| [14.03](ch14-git-folders-and-bundle-configuration/14.03-declarative-automation-bundles-resources.yml) | Declarative Automation Bundles > Resources | yaml |
| [14.04](ch14-git-folders-and-bundle-configuration/14.04-variables-and-overrides-declaring-and-using.yml) | Variables and overrides > Declaring and using variables | yaml |
| [14.05](ch14-git-folders-and-bundle-configuration/14.05-variables-and-overrides-lookup-variables.yml) | Variables and overrides > Lookup variables | yaml |
| [14.06](ch14-git-folders-and-bundle-configuration/14.06-variables-and-overrides-targets-and-overrides.yml) | Variables and overrides > Targets and overrides | yaml |
| [14.07](ch14-git-folders-and-bundle-configuration/14.07-lab-put-the-project-in-git-and-describe-it-as-a.py) | Lab 14: Put the project in Git and describe it as a bundle > Part A: Git folders | python |
| [14.08](ch14-git-folders-and-bundle-configuration/14.08-lab-put-the-project-in-git-and-describe-it-as-a.yml) | Lab 14: Put the project in Git and describe it as a bundle > Part B: Describe the job as a bundle | yaml (fragment) |
| [14.09](ch14-git-folders-and-bundle-configuration/14.09-lab-put-the-project-in-git-and-describe-it-as-a.yml) | Lab 14: Put the project in Git and describe it as a bundle > Part B: Describe the job as a bundle | yaml |
| [14.10](ch14-git-folders-and-bundle-configuration/14.10-lab-put-the-project-in-git-and-describe-it-as-a.sh) | Lab 14: Put the project in Git and describe it as a bundle > Part B: Describe the job as a bundle | bash |
| [14.11](ch14-git-folders-and-bundle-configuration/14.11-lab-put-the-project-in-git-and-describe-it-as-a.sh) | Lab 14: Put the project in Git and describe it as a bundle > Part B: Describe the job as a bundle | bash |

## Chapter 15: Deploying with Bundles and the CLI

| Listing | Section | Language |
| --- | --- | --- |
| [15.01](ch15-deploying-with-bundles-and-the-cli/15.01-the-bundle-lifecycle-running-jobs-and-pipelines.sh) | The bundle lifecycle > Running jobs and pipelines | bash |
| [15.02](ch15-deploying-with-bundles-and-the-cli/15.02-packaging-jobs-and-pipelines-together.yml) | Packaging jobs and pipelines together | yaml (fragment) |
| [15.03](ch15-deploying-with-bundles-and-the-cli/15.03-promoting-from-dev-to-prod.sh) | Promoting from dev to prod | bash |
| [15.04](ch15-deploying-with-bundles-and-the-cli/15.04-automating-with-ci-cd.yml) | Automating with CI/CD | yaml |
| [15.05](ch15-deploying-with-bundles-and-the-cli/15.05-lab-deploy-the-retail-bundle-step-1-install-and.sh) | Lab 15: Deploy the retail bundle > Step 1: Install and sign in | bash |
| [15.06](ch15-deploying-with-bundles-and-the-cli/15.06-lab-deploy-the-retail-bundle-step-1-install-and.sh) | Lab 15: Deploy the retail bundle > Step 1: Install and sign in | bash (fragment) |
| [15.07](ch15-deploying-with-bundles-and-the-cli/15.07-lab-deploy-the-retail-bundle-step-2-validate-plan.sh) | Lab 15: Deploy the retail bundle > Step 2: Validate, plan and deploy to dev | bash |
| [15.08](ch15-deploying-with-bundles-and-the-cli/15.08-lab-deploy-the-retail-bundle-step-3-run-it-from.sh) | Lab 15: Deploy the retail bundle > Step 3: Run it from the CLI | bash |
| [15.09](ch15-deploying-with-bundles-and-the-cli/15.09-lab-deploy-the-retail-bundle-step-3-run-it-from.sh) | Lab 15: Deploy the retail bundle > Step 3: Run it from the CLI | bash |
| [15.10](ch15-deploying-with-bundles-and-the-cli/15.10-lab-deploy-the-retail-bundle-step-4-add-the-gold.sh) | Lab 15: Deploy the retail bundle > Step 4: Add the gold pipeline | bash |
| [15.11](ch15-deploying-with-bundles-and-the-cli/15.11-lab-deploy-the-retail-bundle-step-5-promote-to.sql) | Lab 15: Deploy the retail bundle > Step 5: Promote to prod | sql |
| [15.12](ch15-deploying-with-bundles-and-the-cli/15.12-lab-deploy-the-retail-bundle-step-6-clean-up-dev.sh) | Lab 15: Deploy the retail bundle > Step 6: Clean up dev | bash |

## Chapter 16: Monitoring Jobs and Diagnosing Failures

| Listing | Section | Language |
| --- | --- | --- |
| [16.01](ch16-monitoring-jobs-and-diagnosing-failures/16.01-spotting-trends-against-a-baseline-with-system.sql) | Spotting trends against a baseline > With system tables | sql |
| [16.02](ch16-monitoring-jobs-and-diagnosing-failures/16.02-spotting-trends-against-a-baseline-with-system.sql) | Spotting trends against a baseline > With system tables | sql |
| [16.03](ch16-monitoring-jobs-and-diagnosing-failures/16.03-lab-diagnose-three-broken-jobs-job-1-the-upstream.sql) | Lab 16: Diagnose three broken jobs > Job 1: The upstream blocker | sql |
| [16.04](ch16-monitoring-jobs-and-diagnosing-failures/16.04-lab-diagnose-three-broken-jobs-job-2-the-missing.py) | Lab 16: Diagnose three broken jobs > Job 2: The missing library | python |
| [16.05](ch16-monitoring-jobs-and-diagnosing-failures/16.05-lab-diagnose-three-broken-jobs-job-3-the.py) | Lab 16: Diagnose three broken jobs > Job 3: The overloaded driver | python |
| [16.06](ch16-monitoring-jobs-and-diagnosing-failures/16.06-lab-diagnose-three-broken-jobs-job-3-the.py) | Lab 16: Diagnose three broken jobs > Job 3: The overloaded driver | python |
| [16.07](ch16-monitoring-jobs-and-diagnosing-failures/16.07-lab-diagnose-three-broken-jobs-job-3-the.sql) | Lab 16: Diagnose three broken jobs > Job 3: The overloaded driver | sql |

## Chapter 17: Spark UI Bottlenecks and Table Optimization

| Listing | Section | Language |
| --- | --- | --- |
| [17.01](ch17-spark-ui-bottlenecks-and-table-optimization/17.01-table-layout-from-partitioning-to-liquid.sql) | Table layout: from partitioning to liquid clustering > Creating a clustered table | sql |
| [17.02](ch17-spark-ui-bottlenecks-and-table-optimization/17.02-table-layout-from-partitioning-to-liquid.sql) | Table layout: from partitioning to liquid clustering > Creating a clustered table | sql |
| [17.03](ch17-spark-ui-bottlenecks-and-table-optimization/17.03-table-layout-from-partitioning-to-liquid.sql) | Table layout: from partitioning to liquid clustering > Changing keys | sql |
| [17.04](ch17-spark-ui-bottlenecks-and-table-optimization/17.04-lab-find-a-skewed-join-and-cluster-the-orders.py) | Lab 17: Find a skewed join and cluster the orders > Part A: Skew in the Spark UI (Full workspace) | python |
| [17.05](ch17-spark-ui-bottlenecks-and-table-optimization/17.05-lab-find-a-skewed-join-and-cluster-the-orders.py) | Lab 17: Find a skewed join and cluster the orders > Part A: Skew in the Spark UI (Full workspace) | python |
| [17.06](ch17-spark-ui-bottlenecks-and-table-optimization/17.06-lab-find-a-skewed-join-and-cluster-the-orders.py) | Lab 17: Find a skewed join and cluster the orders > Part A: Skew in the Spark UI (Full workspace) | python |
| [17.07](ch17-spark-ui-bottlenecks-and-table-optimization/17.07-lab-find-a-skewed-join-and-cluster-the-orders.sql) | Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition) | sql |
| [17.08](ch17-spark-ui-bottlenecks-and-table-optimization/17.08-lab-find-a-skewed-join-and-cluster-the-orders.sql) | Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition) | sql |
| [17.09](ch17-spark-ui-bottlenecks-and-table-optimization/17.09-lab-find-a-skewed-join-and-cluster-the-orders.sql) | Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition) | sql |
| [17.10](ch17-spark-ui-bottlenecks-and-table-optimization/17.10-lab-find-a-skewed-join-and-cluster-the-orders.sql) | Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition) | sql |
| [17.11](ch17-spark-ui-bottlenecks-and-table-optimization/17.11-lab-find-a-skewed-join-and-cluster-the-orders.sql) | Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition) | sql |
| [17.12](ch17-spark-ui-bottlenecks-and-table-optimization/17.12-lab-find-a-skewed-join-and-cluster-the-orders.sql) | Lab 17: Find a skewed join and cluster the orders > Part C: Liquid clustering and predictive optimization (Free Edition) | sql |

## Chapter 18: Managed Tables, External Tables and Privileges

| Listing | Section | Language |
| --- | --- | --- |
| [18.01](ch18-managed-tables-external-tables-and-privileges/18.01-managed-and-external-tables-storage-credentials.sql) | Managed and external tables > Storage credentials and external locations | sql |
| [18.02](ch18-managed-tables-external-tables-and-privileges/18.02-managed-and-external-tables-dropping-and.sql) | Managed and external tables > Dropping and recovering | sql |
| [18.03](ch18-managed-tables-external-tables-and-privileges/18.03-managed-and-external-tables-converting-external.sql) | Managed and external tables > Converting external to managed | sql |
| [18.04](ch18-managed-tables-external-tables-and-privileges/18.04-privileges-what-a-query-needs.sql) | Privileges > What a query needs | sql |
| [18.05](ch18-managed-tables-external-tables-and-privileges/18.05-privileges-inheritance.sql) | Privileges > Inheritance | sql |
| [18.06](ch18-managed-tables-external-tables-and-privileges/18.06-privileges-revoking-and-checking.sql) | Privileges > Revoking and checking | sql |
| [18.07](ch18-managed-tables-external-tables-and-privileges/18.07-privileges-ownership.sql) | Privileges > Ownership | sql |
| [18.08](ch18-managed-tables-external-tables-and-privileges/18.08-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part A: Drop and recover a managed table (Free Edition) | sql |
| [18.09](ch18-managed-tables-external-tables-and-privileges/18.09-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part A: Drop and recover a managed table (Free Edition) | sql |
| [18.10](ch18-managed-tables-external-tables-and-privileges/18.10-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace) | sql |
| [18.11](ch18-managed-tables-external-tables-and-privileges/18.11-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace) | sql |
| [18.12](ch18-managed-tables-external-tables-and-privileges/18.12-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace) | sql |
| [18.13](ch18-managed-tables-external-tables-and-privileges/18.13-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part B: External table to managed (Full workspace) | sql |
| [18.14](ch18-managed-tables-external-tables-and-privileges/18.14-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part C: Read access for analysts (Free Edition) | sql |
| [18.15](ch18-managed-tables-external-tables-and-privileges/18.15-lab-convert-an-external-table-and-give-analysts.sql) | Lab 18: Convert an external table and give analysts read access > Part C: Read access for analysts (Free Edition) | sql |

## Chapter 19: Row Filters, Column Masks and ABAC

| Listing | Section | Language |
| --- | --- | --- |
| [19.01](ch19-row-filters-column-masks-and-abac/19.01-four-ways-to-control-what-a-user-sees-dynamic.sql) | Four ways to control what a user sees > Dynamic views | sql |
| [19.02](ch19-row-filters-column-masks-and-abac/19.02-row-filters.sql) | Row filters | sql |
| [19.03](ch19-row-filters-column-masks-and-abac/19.03-row-filters.sql) | Row filters | sql |
| [19.04](ch19-row-filters-column-masks-and-abac/19.04-row-filters.sql) | Row filters | sql |
| [19.05](ch19-row-filters-column-masks-and-abac/19.05-column-masks.sql) | Column masks | sql |
| [19.06](ch19-row-filters-column-masks-and-abac/19.06-column-masks.sql) | Column masks | sql |
| [19.07](ch19-row-filters-column-masks-and-abac/19.07-column-masks.sql) | Column masks | sql |
| [19.08](ch19-row-filters-column-masks-and-abac/19.08-attribute-based-access-control-abac-governed-tags.sql) | Attribute-based access control (ABAC) > Governed tags | sql |
| [19.09](ch19-row-filters-column-masks-and-abac/19.09-attribute-based-access-control-abac-writing.sql) | Attribute-based access control (ABAC) > Writing policies | sql |
| [19.10](ch19-row-filters-column-masks-and-abac/19.10-lab-filter-mask-then-move-to-a-policy.sql) | Lab 19: Filter, mask, then move to a policy | sql |
| [19.11](ch19-row-filters-column-masks-and-abac/19.11-lab-filter-mask-then-move-to-a-policy-part-a-row.sql) | Lab 19: Filter, mask, then move to a policy > Part A: Row filter (Free Edition) | sql |
| [19.12](ch19-row-filters-column-masks-and-abac/19.12-lab-filter-mask-then-move-to-a-policy-part-a-row.sql) | Lab 19: Filter, mask, then move to a policy > Part A: Row filter (Free Edition) | sql |
| [19.13](ch19-row-filters-column-masks-and-abac/19.13-lab-filter-mask-then-move-to-a-policy-part-a-row.sql) | Lab 19: Filter, mask, then move to a policy > Part A: Row filter (Free Edition) | sql |
| [19.14](ch19-row-filters-column-masks-and-abac/19.14-lab-filter-mask-then-move-to-a-policy-part-b.sql) | Lab 19: Filter, mask, then move to a policy > Part B: Column mask (Free Edition) | sql |
| [19.15](ch19-row-filters-column-masks-and-abac/19.15-lab-filter-mask-then-move-to-a-policy-part-b.sql) | Lab 19: Filter, mask, then move to a policy > Part B: Column mask (Free Edition) | sql |
| [19.16](ch19-row-filters-column-masks-and-abac/19.16-lab-filter-mask-then-move-to-a-policy-part-c.sql) | Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace) | sql |
| [19.17](ch19-row-filters-column-masks-and-abac/19.17-lab-filter-mask-then-move-to-a-policy-part-c.sql) | Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace) | sql |
| [19.18](ch19-row-filters-column-masks-and-abac/19.18-lab-filter-mask-then-move-to-a-policy-part-c.sql) | Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace) | sql |
| [19.19](ch19-row-filters-column-masks-and-abac/19.19-lab-filter-mask-then-move-to-a-policy-part-c.sql) | Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace) | sql |
| [19.20](ch19-row-filters-column-masks-and-abac/19.20-lab-filter-mask-then-move-to-a-policy-part-c.sql) | Lab 19: Filter, mask, then move to a policy > Part C: Replace the mask with an ABAC policy (Full workspace) | sql |

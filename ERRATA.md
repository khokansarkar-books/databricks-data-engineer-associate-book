# Errata and notes

This file lists corrections to the listings printed in the book, how the project in `retail_pipeline/` differs from the printed listings, what is not included, and what has been tested. The files in `chapters/` stay exactly as printed; corrections are made in `retail_pipeline/` and recorded here.

## Corrections to printed listings

| Listing | Where | Problem | Correction |
| --- | --- | --- | --- |
| [15.11](chapters/ch15-deploying-with-bundles-and-the-cli/15.11-lab-deploy-the-retail-bundle-step-5-promote-to.sql) | Lab 15, Step 5: Promote to prod | One block mixes a SQL statement with CLI commands, so neither the SQL editor nor a terminal can run it as printed. | Run `CREATE CATALOG IF NOT EXISTS retail_prod;` in the SQL editor or a notebook. Then run the three `databricks bundle` commands in a terminal, from the bundle folder. |

## How the project differs from the printed listings

| Change | Why |
| --- | --- |
| `ingest_orders` and `build_silver` read the `catalog` job parameter, as `validate` does in Lab 14. As printed, they use `retail` directly. | So a `prod` deployment writes to `retail_prod`, not to the dev catalog. The book tells you not to run the prod job in Lab 15, so the printed versions are safe there. |
| `retail_pipelines/gold.sql` reads `${source_catalog}`, set in the pipeline's `configuration`. As printed in Lab 10, it reads `retail` directly. | Same reason: dev reads `retail`, prod reads `retail_prod`. |
| The `retail_gold` pipeline has its own file, `resources/retail_gold.pipeline.yml`. The book adds it to `resources/retail_daily.job.yml`. | Easier to find. The bundle includes `resources/*.yml`, so the result is the same. |
| `databricks.yml` has no `workspace.host`. The book's version has `https://<your-workspace-url>`. | The CLI then uses the workspace from `databricks auth login`, so the bundle deploys without editing. |
| The setup notebooks write all the sample files at once, from `setup/retail_data.py`. | The labs create the data step by step (Labs 1, 2, 5, 6 and 8). The generated files are byte-for-byte the same as the book's listings, except that the 45 returns arrive in one file, not three pages. |
| The CI workflow from Chapter 15 is in `retail_pipeline/ci/`, not `.github/workflows/`. | So it does not try to deploy from this repository. Copy it to `.github/workflows/` in your own repository. |

## Not included

- **Lab 6, Parts A and B:** the managed connector and the JDBC read need your own database.
- **The full Chapter 12 job:** the `check_valid` condition, `alert_bad_data`, `refresh_daily_sales`, `region_reports` and `log_run` tasks are built in the UI in Lab 12. The bundle in Chapters 14 and 15, and so this project, deploys the core path: ingest, silver, validate and gold. The notebook code for those tasks is in `chapters/ch12-building-lakeflow-jobs/`.
- **Chapter 16's failure exercises and Chapter 17's skew lab:** these break things on purpose, so they stay as separate listings.
- **Governance (Chapters 18 and 19):** grants, row filters, column masks and the ABAC policy act on your account's groups and governed tags, so they stay as separate listings.

## What has been tested

Tested locally with open-source Spark 4.x and Python 3.13 (`pytest -q`):

- The setup generator writes the same files as the book's Lab 1, Lab 5 and Lab 6 listings
- `build_silver` and `validate` run against the generated data. The results match the book: 1,635 bronze rows, 1,600 silver orders, 14 missing amounts, the channel counts, 0 orphan orders, 500 customers with 10 missing emails, and all eight daily sales totals in Lab 10
- Every Python, YAML, JSON and shell file parses. Every SQL statement parses with sqlglot's Databricks dialect, except Databricks-only statements that sqlglot does not know (`RESTORE`, `UNDROP`, `DESCRIBE DETAIL`, `CLUSTER BY`, pipeline `EXPECT` clauses)
- The bundle's tasks point to notebooks and a pipeline source that exist

Not yet tested on Databricks:

- Auto Loader (`cloudFiles`): it is not available in open-source Spark, so the local test uses an equivalent batch read of the same files
- Deploying and running the bundle, the `retail_gold` pipeline and its `${source_catalog}` configuration value
- Unity Catalog grants, row filters, column masks, ABAC policies and system tables

If something fails in your workspace, please open an issue with the chapter, the listing number and the error message.

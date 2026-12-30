<p align="center">
  <img src="docs/images/cover.jpg" width="240" alt="Databricks Certified Data Engineer Associate Study Guide, cover">
</p>

<h1 align="center">Databricks Certified Data Engineer Associate Study Guide</h1>

<p align="center">
  <b>Hands-on labs, exam traps and two full practice exams</b><br>
  Companion code for the book by Khokan Sarkar<br>
  January 2027 edition · The Databricks Certification Series<br>
  Get the book on Amazon: <a href="https://www.amazon.com/dp/B0HXZYB9PG">Kindle</a> · <a href="https://www.amazon.com/dp/B0HXZSMWW3">Paperback</a> · <a href="https://www.amazon.com/dp/B0HXZHKGJ9">Hardcover</a>
</p>

## About the book

The book prepares you for the Databricks Certified Data Engineer Associate exam by building the pipelines it asks about. It follows the exam guide section by section and teaches every objective through one retail project that grows from raw files into a governed, scheduled and deployed lakehouse.

## What you will build

- A retail dataset of customers, eight days of orders, click events and returns, generated with plain Python
- Bronze tables loaded with `COPY INTO` and Auto Loader, including a file that arrives with a new column
- Silver tables cleaned with `try_cast`, deduplicated with window functions and checked for orphan orders
- Gold objects: a daily sales materialized view and a Lakeflow pipeline with three data quality expectations
- A Lakeflow job that ingests, builds silver, validates and refreshes gold, passing values between tasks
- A Declarative Automation Bundle that deploys the job and the pipeline to `dev` and `prod`
- Unity Catalog grants, row filters, column masks and an attribute-based masking policy

## What is here

| Folder | What it holds |
| --- | --- |
| [`chapters/`](chapters/) | All 214 listings from Chapters 1 to 19, as printed, one file each, with an [index](chapters/README.md) |
| [`retail_pipeline/`](retail_pipeline/) | The finished project from Chapters 12 to 15: a bundle with the `retail_daily` job, the `retail_gold` pipeline, the notebooks and setup notebooks |
| [`tests/`](tests/) | Local tests: the project run end to end in open-source Spark against the numbers the book prints, and parse checks for every file |
| [`ERRATA.md`](ERRATA.md) | Corrections to printed listings, what the project adds, and what has and has not been tested |

## Requirements

- A Databricks workspace. **Databricks Free Edition** runs the project and most labs; lab parts marked *Full workspace* (in Chapters 6, 11, 15, 17, 18 and 19) need a trial or paid workspace
- The [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/install) to deploy the bundle (Chapter 15)
- For the local tests only: Python 3.10 or later, Java 17 and the packages in `requirements-dev.txt`

## Run the project

**1. Get the code into your workspace.** Clone this repository on your computer, or add it to your workspace as a Git folder (Chapter 14).

**2. Set up the data.** In the workspace, open `retail_pipeline/setup/` and run these notebooks in order on serverless compute. Each has a `catalog` widget that defaults to `retail`.

| Notebook | What it does |
| --- | --- |
| `01_create_objects` | Creates the `retail` catalog, the `bronze`, `silver` and `gold` schemas and the `landing` volume |
| `02_generate_data` | Writes 500 customers, 1,600 orders over eight days and 45 returns into the volume |
| `03_customers` | Builds `bronze.customers` and `silver.customers` |

**3. Deploy and run the bundle.** From the `retail_pipeline` folder on your computer:

```bash
databricks auth login --host https://<your-workspace-url>
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev retail_daily
```

**4. Optional.** Run `setup/04_gold_daily_sales` to create the daily sales materialized view from Lab 10.

## Expected results

| Check | Expected |
| --- | --- |
| `retail.bronze.orders` after the first run | 1,635 rows |
| `retail.silver.orders` | 1,600 rows, one per order |
| `validate` task value `orphan_count` | 0 |
| `retail.gold.orders_checked` | 1,600 rows; `has_amount` warns on 14 |
| `retail.gold.returns_by_reason` | 4 reasons, 45 returns |
| Daily sales on 2026-01-01 (optional step) | 200 orders, 66,359.50 |

## Clean up

```bash
databricks bundle destroy -t dev
```

Then drop the data with `DROP CATALOG retail CASCADE;` in the SQL editor, if you no longer need it.

## Run the tests locally

```bash
pip install -r requirements-dev.txt
pytest -q
```

The tests generate the dataset, run the `build_silver` and `validate` notebooks in local Spark, and compare the results with the counts and daily totals printed in the book. They also parse every Python, SQL, YAML, JSON and shell file. GitHub Actions runs them on every push.

## From the book

<p align="center">
  <img src="docs/images/architecture.png" width="760" alt="Databricks control plane and compute planes"><br>
  <i>Chapter 2: Databricks manages the work; your data is processed in the compute plane.</i>
</p>

<p align="center">
  <img src="docs/images/catalog-schema-object.png" width="760" alt="Unity Catalog three-level namespace"><br>
  <i>Chapter 2: every table is named catalog.schema.object.</i>
</p>

<p align="center">
  <img src="docs/images/retail-daily-job.png" width="760" alt="The retail daily job"><br>
  <i>Chapter 12: the retail job ingests in parallel, validates, then branches.</i>
</p>

## On the website

- [Posts from this book](https://khokansarkar-books.github.io/books/databricks-data-engineer-associate/#posts): short, practical fixes for real problems
- [Free practice exam](https://khokansarkar-books.github.io/practice/databricks-data-engineer-associate/): 150 original questions, timed or by section

## Also in The Databricks Certification Series

- **Databricks Certified Data Engineer Professional Study Guide** (book 2): [Kindle](https://www.amazon.com/dp/B0HW61BS88) · [Paperback](https://www.amazon.com/dp/B0HXZ54TZB) · [Hardcover](https://www.amazon.com/dp/B0HXZBK617) · [companion code](https://github.com/khokansarkar-books/databricks-data-engineer-professional-book)

Find the series on Amazon: [Khokan Sarkar, Databricks](https://www.amazon.com/s?k=Khokan+Sarkar+Databricks)

## Licence

The code in this repository is under the [MIT licence](LICENSE): use and adapt it in your own projects. The book's text, diagrams, cover and the images in `docs/images` are not covered by that licence and remain all rights reserved.

Found a problem? Open an issue with the chapter, the listing number and the error message.

Databricks is a trademark of its owner. This is an independent project, not affiliated with or endorsed by Databricks, Inc.

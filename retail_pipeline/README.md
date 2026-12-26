# retail_pipeline

The retail project as it stands at the end of Chapter 15: a Declarative Automation Bundle with the `retail_daily` job and the `retail_gold` pipeline.

```
retail_pipeline/
├── databricks.yml                  bundle name, catalog variable, dev and prod targets
├── resources/
│   ├── retail_daily.job.yml        ingest_orders → build_silver → validate → refresh_gold
│   └── retail_gold.pipeline.yml    serverless pipeline over retail_pipelines/gold.sql
├── retail_jobs/                    the three notebook tasks (Labs 12 and 14)
├── retail_pipelines/gold.sql       returns, returns by reason, orders checked (Lab 10)
├── setup/                          notebooks that create the catalog and the sample data
└── ci/deploy-retail-pipeline.yml   the GitHub Actions workflow from Chapter 15
```

Run the setup notebooks first, then deploy from this folder:

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev retail_daily
```

See the [main README](../README.md) for the full steps and expected results, and [ERRATA.md](../ERRATA.md) for how this differs from the printed listings.

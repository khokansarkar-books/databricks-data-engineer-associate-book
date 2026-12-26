# Chapter 15: Deploying with Bundles and the CLI
# Section: The bundle lifecycle > Running jobs and pipelines

# Run the whole job, passing a job parameter
databricks bundle run -t dev retail_daily --params catalog=retail

# Run only one task, plus everything after it
databricks bundle run -t dev retail_daily --only build_silver+

# Refresh one pipeline, recomputing everything
databricks bundle run -t dev retail_gold --full-refresh-all

# Chapter 15: Deploying with Bundles and the CLI
# Section: Lab 15: Deploy the retail bundle > Step 4: Add the gold pipeline

databricks bundle plan -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev retail_daily

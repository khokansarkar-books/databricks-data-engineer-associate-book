# Chapter 15: Deploying with Bundles and the CLI
# Section: Lab 15: Deploy the retail bundle > Step 2: Validate, plan and deploy to dev

databricks bundle validate -t dev
databricks bundle plan -t dev
databricks bundle deploy -t dev
databricks bundle summary -t dev

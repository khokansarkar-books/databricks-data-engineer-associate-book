-- Chapter 15: Deploying with Bundles and the CLI
-- Section: Lab 15: Deploy the retail bundle > Step 5: Promote to prod

CREATE CATALOG IF NOT EXISTS retail_prod;
databricks bundle validate -t prod
databricks bundle deploy -t prod
databricks bundle summary -t prod

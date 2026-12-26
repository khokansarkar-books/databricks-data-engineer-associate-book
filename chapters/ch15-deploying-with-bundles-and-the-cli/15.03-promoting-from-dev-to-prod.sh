# Chapter 15: Deploying with Bundles and the CLI
# Section: Promoting from dev to prod

databricks bundle deploy -t dev     # your prefixed copy, schedules paused
databricks bundle deploy -t prod    # the shared copy, as the production identity

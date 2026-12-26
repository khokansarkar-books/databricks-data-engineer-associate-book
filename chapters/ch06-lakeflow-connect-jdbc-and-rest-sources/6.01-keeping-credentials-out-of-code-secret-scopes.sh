# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Keeping credentials out of code > Secret scopes

databricks secrets create-scope retail-sources
databricks secrets put-secret retail-sources crm-db-user
databricks secrets put-secret retail-sources crm-db-password

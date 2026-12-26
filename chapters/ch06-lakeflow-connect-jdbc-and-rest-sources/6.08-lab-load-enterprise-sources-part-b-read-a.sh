# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Lab 6: Load enterprise sources > Part B: Read a database over JDBC (Full workspace)

databricks secrets create-scope retail-sources
databricks secrets put-secret retail-sources crm-db-user
databricks secrets put-secret retail-sources crm-db-password

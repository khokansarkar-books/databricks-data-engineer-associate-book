# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Keeping credentials out of code > Secret scopes

user = dbutils.secrets.get(scope="retail-sources", key="crm-db-user")
password = dbutils.secrets.get(scope="retail-sources", key="crm-db-password")

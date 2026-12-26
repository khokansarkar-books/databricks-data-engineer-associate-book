# Chapter 8: From Bronze to Silver
# Section: Cleaning strings > Splitting a column

customers.withColumn("email_domain", F.split("email", "@").getItem(1))

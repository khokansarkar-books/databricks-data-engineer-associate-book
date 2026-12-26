# Chapter 5: Loading Files with COPY INTO and Auto Loader
# Section: Lab 5: Load the orders both ways > Step 7: Look at the schema history

display(dbutils.fs.ls(f"{base}/_checkpoints/orders/_schemas"))

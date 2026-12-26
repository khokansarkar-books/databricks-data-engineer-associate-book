# Chapter 12: Building Lakeflow Jobs
# Section: Passing information between tasks > Task values

count = dbutils.jobs.taskValues.get(taskKey="validate", key="orphan_count", debugValue=0)

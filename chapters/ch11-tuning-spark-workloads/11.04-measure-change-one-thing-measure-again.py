# Chapter 11: Tuning Spark Workloads
# Section: Measure, change one thing, measure again

import time
start = time.time()
result_df.write.format("noop").mode("overwrite").save()
print(f"{time.time() - start:.1f} s")

# Chapter 11: Tuning Spark Workloads
# Section: Lab 11: Tune a join and measure it > Part A: Shuffle partitions and broadcast hints (Free Edition)

big_orders.join(customers, "customer_id").explain()
big_orders.join(F.broadcast(customers), "customer_id").explain()

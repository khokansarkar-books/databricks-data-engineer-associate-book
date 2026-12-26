# Chapter 9: Joins, Deduplication and Aggregation
# Section: Aggregation > summary and describe

orders.select("quantity", "order_amount").summary("count", "mean", "50%", "max").display()

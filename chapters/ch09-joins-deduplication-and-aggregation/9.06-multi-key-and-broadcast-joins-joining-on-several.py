# Chapter 9: Joins, Deduplication and Aggregation
# Section: Multi-key and broadcast joins > Joining on several columns

orders.join(event_items, on=["customer_id", "product_id"], how="inner")

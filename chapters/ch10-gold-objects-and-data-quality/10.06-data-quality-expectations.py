# Chapter 10: Gold Objects and Data Quality
# Section: Data quality > Expectations

@dp.materialized_view
@dp.expect_or_fail("valid_order_id", "order_id IS NOT NULL")
@dp.expect_or_drop("positive_quantity", "quantity > 0")
@dp.expect("has_amount", "order_amount IS NOT NULL")
def orders_checked():
    return spark.read.table("retail.silver.orders")

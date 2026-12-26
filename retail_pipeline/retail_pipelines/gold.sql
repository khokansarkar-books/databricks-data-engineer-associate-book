-- Lab 10, Step 5: returns, returns by reason, and orders checked by three expectations.
-- ${source_catalog} is set by the pipeline's configuration (retail in dev, retail_prod in prod).

CREATE OR REFRESH STREAMING TABLE returns_bronze
AS SELECT * FROM STREAM read_files('/Volumes/${source_catalog}/bronze/landing/returns', format => 'json');

CREATE OR REFRESH MATERIALIZED VIEW returns_by_reason
AS SELECT reason, count(*) AS returns FROM returns_bronze GROUP BY reason;

CREATE OR REFRESH MATERIALIZED VIEW orders_checked (
  CONSTRAINT valid_order_id    EXPECT (order_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT positive_quantity EXPECT (quantity > 0)         ON VIOLATION DROP ROW,
  CONSTRAINT has_amount        EXPECT (order_amount IS NOT NULL)
)
AS SELECT * FROM ${source_catalog}.silver.orders;

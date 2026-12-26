# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Lab 6: Load enterprise sources > Part C: Load a REST feed (Free Edition)

if spark.catalog.tableExists("retail.bronze.returns"):
    since = spark.sql("SELECT max(updated_at) FROM retail.bronze.returns").first()[0]
else:
    since = "1900-01-01T00:00:00Z"

run_id = time.strftime("%Y%m%d%H%M%S")
page, written = 1, 0
while True:
    body = fake_api(page, since)
    if body["records"]:
        with open(f"{landing}/returns_{run_id}_{page:04d}.json", "w") as f:
            for record in body["records"]:
                f.write(json.dumps(record) + "\n")
        written += len(body["records"])
    if not body["next_page"]:
        break
    page += 1

print(f"Fetched {written} records updated after {since}")

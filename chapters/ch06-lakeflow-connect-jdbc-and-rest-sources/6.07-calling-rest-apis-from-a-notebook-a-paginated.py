# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Calling REST APIs from a notebook > A paginated fetch

import json
import time
import requests

token = dbutils.secrets.get("retail-sources", "returns-api-token")
base_url = "https://api.example.com/v1/returns"
landing = "/Volumes/retail/bronze/landing/returns"
run_id = time.strftime("%Y%m%d%H%M%S")

def get_page(page, since):
    for attempt in range(3):
        response = requests.get(
            base_url,
            headers={"Authorization": f"Bearer {token}"},
            params={"page": page, "updated_since": since},
            timeout=30,
        )
        if response.status_code == 429 or response.status_code >= 500:
            time.sleep(2 ** attempt)  # back off, then retry
            continue
        response.raise_for_status()
        return response.json()
    raise RuntimeError(f"Page {page} failed after 3 attempts")

page, since = 1, "2026-01-01T00:00:00Z"
while True:
    body = get_page(page, since)
    with open(f"{landing}/returns_{run_id}_{page:04d}.json", "w") as f:
        json.dump(body["records"], f)
    if not body.get("next_page"):
        break
    page += 1

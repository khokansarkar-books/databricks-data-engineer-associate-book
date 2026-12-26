# Chapter 6: Lakeflow Connect, JDBC and REST Sources
# Section: Lab 6: Load enterprise sources > Part C: Load a REST feed (Free Edition)
# Fragment: replace the <placeholders> or ... before running.

import json
import os
import random
import time

landing = "/Volumes/retail/bronze/landing/returns"
os.makedirs(landing, exist_ok=True)

random.seed(6)
RECORDS = [
    {
        "return_id": f"R{n:04d}",
        "order_id": f"O{random.randint(1, 1400):06d}",
        "reason": random.choice(["damaged", "wrong item", "late", "changed mind"]),
        "updated_at": f"2026-01-{1 + n % 7:02d}T12:00:00Z",
    }
    for n in range(1, 46)
]

def fake_api(page, since, page_size=20):
    """Stands in for GET /v1/returns?page=...&updated_since=..."""
    rows = [r for r in RECORDS if r["updated_at"] > since]
    start = (page - 1) * page_size
    return {
        "records": rows[start:start + page_size],
        "next_page": page + 1 if start + page_size < len(rows) else None,
    }

# Chapter 5: Loading Files with COPY INTO and Auto Loader
# Section: Lab 5: Load the orders both ways > Step 4: A new file arrives with a new column

import csv
import random
from datetime import datetime, timedelta

random.seed(8)
start = datetime(2026, 1, 8)
path = "/Volumes/retail/bronze/landing/orders/orders_2026-01-08.csv"

with open(path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "customer_id", "product_id", "quantity",
                     "amount", "ordered_at", "channel"])
    for n in range(1401, 1601):
        quantity = random.randint(1, 5)
        writer.writerow([
            f"O{n:06d}",
            f"C{random.randint(1, 500):04d}",
            f"P{random.randint(1, 50):03d}",
            quantity,
            f"{random.uniform(5, 250) * quantity:.2f}",
            (start + timedelta(seconds=random.randrange(86400))).isoformat(),
            random.choice(["web", "store", "app"]),
        ])

print("Wrote 200 orders with a channel column")

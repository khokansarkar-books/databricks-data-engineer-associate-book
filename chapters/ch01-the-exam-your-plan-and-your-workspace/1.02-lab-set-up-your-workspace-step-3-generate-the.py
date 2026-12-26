# Chapter 1: The Exam, Your Plan and Your Workspace
# Section: Lab 1: Set up your workspace > Step 3: Generate the dataset

import csv
import json
import os
import random
from datetime import date, datetime, timedelta

BASE = "/Volumes/retail/bronze/landing"
START = date(2026, 1, 1)
DAYS = 7
ORDERS_PER_DAY = 200

random.seed(42)

REGIONS = ["North", "South", "East", "West"]
PRODUCTS = [(f"P{n:03d}", round(random.uniform(5, 250), 2)) for n in range(1, 51)]


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


# 500 customers; every 50th email is missing
customers = [
    (
        f"C{n:04d}",
        f"Customer {n}",
        "" if n % 50 == 0 else f"customer{n}@example.com",
        random.choice(REGIONS),
    )
    for n in range(1, 501)
]
write_csv(
    f"{BASE}/customers/customers.csv",
    ["customer_id", "name", "email", "region"],
    customers,
)

# One CSV file of orders and one JSON file of click events per day
order_no = 1
for d in range(DAYS):
    day = START + timedelta(days=d)
    midnight = datetime(day.year, day.month, day.day)
    orders, events = [], []
    for _ in range(ORDERS_PER_DAY):
        order_id = f"O{order_no:06d}"
        customer_id = random.choice(customers)[0]
        product_id, price = random.choice(PRODUCTS)
        quantity = random.randint(1, 5)
        ordered_at = midnight + timedelta(seconds=random.randrange(86400))
        amount = "N/A" if order_no % 100 == 0 else f"{price * quantity:.2f}"
        orders.append(
            (order_id, customer_id, product_id, quantity, amount, ordered_at.isoformat())
        )
        events.append(
            {
                "event_id": f"E{order_no:06d}",
                "customer_id": customer_id,
                "device": {"type": random.choice(["mobile", "web"]), "os": "unknown"},
                "items": [{"product_id": product_id, "quantity": quantity}]
                if order_no % 20
                else [],
            }
        )
        order_no += 1
    orders.extend(orders[:5])  # five duplicate rows per file

    write_csv(
        f"{BASE}/orders/orders_{day.isoformat()}.csv",
        ["order_id", "customer_id", "product_id", "quantity", "amount", "ordered_at"],
        orders,
    )
    os.makedirs(f"{BASE}/events", exist_ok=True)
    with open(f"{BASE}/events/events_{day.isoformat()}.json", "w") as f:
        for event in events:
            f.write(json.dumps(event) + "\n")

print(f"Wrote {len(customers)} customers and {order_no - 1} unique orders to {BASE}")

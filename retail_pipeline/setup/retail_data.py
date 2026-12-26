"""Sample data for the retail project, exactly as the book's labs generate it.

- write_base_dataset: Lab 1, Step 3 (500 customers, 7 days of orders and click events)
- write_day_eight:    Lab 5, Step 4 (an eighth day of orders with a new channel column)
- write_returns:      Lab 6, Part C (45 returns as JSON lines, as the stand-in API would deliver them)

Only the Python standard library is used. `base` is the landing folder, for example
/Volumes/retail/bronze/landing.
"""
import csv
import json
import os
import random
from datetime import date, datetime, timedelta

START = date(2026, 1, 1)
DAYS = 7
ORDERS_PER_DAY = 200
REGIONS = ["North", "South", "East", "West"]


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def write_base_dataset(base):
    random.seed(42)
    products = [(f"P{n:03d}", round(random.uniform(5, 250), 2)) for n in range(1, 51)]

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
    write_csv(f"{base}/customers/customers.csv", ["customer_id", "name", "email", "region"], customers)

    # One CSV file of orders and one JSON file of click events per day
    order_no = 1
    for d in range(DAYS):
        day = START + timedelta(days=d)
        midnight = datetime(day.year, day.month, day.day)
        orders, events = [], []
        for _ in range(ORDERS_PER_DAY):
            order_id = f"O{order_no:06d}"
            customer_id = random.choice(customers)[0]
            product_id, price = random.choice(products)
            quantity = random.randint(1, 5)
            ordered_at = midnight + timedelta(seconds=random.randrange(86400))
            amount = "N/A" if order_no % 100 == 0 else f"{price * quantity:.2f}"
            orders.append((order_id, customer_id, product_id, quantity, amount, ordered_at.isoformat()))
            events.append(
                {
                    "event_id": f"E{order_no:06d}",
                    "customer_id": customer_id,
                    "device": {"type": random.choice(["mobile", "web"]), "os": "unknown"},
                    "items": [{"product_id": product_id, "quantity": quantity}] if order_no % 20 else [],
                }
            )
            order_no += 1
        orders.extend(orders[:5])  # five duplicate rows per file

        write_csv(
            f"{base}/orders/orders_{day.isoformat()}.csv",
            ["order_id", "customer_id", "product_id", "quantity", "amount", "ordered_at"],
            orders,
        )
        os.makedirs(f"{base}/events", exist_ok=True)
        with open(f"{base}/events/events_{day.isoformat()}.json", "w") as f:
            for event in events:
                f.write(json.dumps(event) + "\n")

    return len(customers), order_no - 1


def write_day_eight(base):
    random.seed(8)
    start = datetime(2026, 1, 8)
    path = f"{base}/orders/orders_2026-01-08.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["order_id", "customer_id", "product_id", "quantity", "amount", "ordered_at", "channel"])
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
    return 200


def write_returns(base):
    landing = f"{base}/returns"
    os.makedirs(landing, exist_ok=True)
    random.seed(6)
    records = [
        {
            "return_id": f"R{n:04d}",
            "order_id": f"O{random.randint(1, 1400):06d}",
            "reason": random.choice(["damaged", "wrong item", "late", "changed mind"]),
            "updated_at": f"2026-01-{1 + n % 7:02d}T12:00:00Z",
        }
        for n in range(1, 46)
    ]
    with open(f"{landing}/returns_initial_0001.json", "w") as f:
        for record in records:
            f.write(json.dumps(record) + "\n")
    return len(records)


def write_all(base):
    customers, orders = write_base_dataset(base)
    extra = write_day_eight(base)
    returns = write_returns(base)
    return customers, orders + extra, returns

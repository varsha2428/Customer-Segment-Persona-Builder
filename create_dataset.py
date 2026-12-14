import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

Path("data").mkdir(exist_ok=True)

columns = [
    "customer_id",
    "city_tier",
    "last_purchase_date",
    "orders_12m",
    "spend_12m",
    "top_category"
]

categories = [
    "Fashion", "Electronics", "Beauty",
    "Home", "Grocery", "Sports"
]

today = date.today()

with open("data/customer_purchases.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()

    for i in range(1, 201):
        days_ago = random.randint(1, 500)

        writer.writerow({
            "customer_id": f"CUST{i:03d}",
            "city_tier": random.choice([1, 2, 3]),
            "last_purchase_date":
                (today - timedelta(days=days_ago)).isoformat(),
            "orders_12m": random.randint(1, 30),
            "spend_12m": random.randint(500, 50000),
            "top_category": random.choice(categories)
        })

print("Dataset created successfully!")
print("Total customers: 200")
print("File: data/customer_purchases.csv")
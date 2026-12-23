
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

OUTPUT = Path("data/retail_orders.csv")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

cities = ["Hyderabad", "Bengaluru", "Chennai", "Mumbai"]

categories = [
    "Electronics", "Clothing", "Grocery", "Furniture",
    "Sports", "Beauty", "Books", "Toys", "Footwear", "Home"
]

products = {
    "Electronics": ["Mobile", "Laptop", "Headphones"],
    "Clothing": ["Shirt", "Jeans", "Jacket"],
    "Grocery": ["Rice", "Oil", "Sugar"],
    "Furniture": ["Chair", "Table", "Sofa"],
    "Sports": ["Football", "Bat", "Racket"],
    "Beauty": ["Cream", "Shampoo", "Perfume"],
    "Books": ["Novel", "Textbook", "Notebook"],
    "Toys": ["Puzzle", "Doll", "Car"],
    "Footwear": ["Shoes", "Sandals", "Slippers"],
    "Home": ["Cookware", "Bedsheet", "Lamp"]
}

payment_methods = ["UPI", "Card", "Cash", "NetBanking"]

headers = [
    "order_id", "order_date", "customer_id", "city",
    "category", "product", "quantity", "unit_price",
    "payment_method"
]

start_date = date(2025, 1, 1)
valid_rows = []

# Generate 245,000 valid, unique transactions.
for i in range(1, 245001):
    order_date = start_date + timedelta(days=(i - 1) % 365)
    category = categories[(i - 1) % len(categories)]

    valid_rows.append([
        f"ORD{i:07d}",
        order_date.isoformat(),
        f"CUST{random.randint(1, 50000):05d}",
        cities[(i - 1) % len(cities)],
        category,
        random.choice(products[category]),
        random.randint(1, 5),
        round(random.uniform(100, 5000), 2),
        random.choice(payment_methods)
    ])

# Add 10,000 duplicate transactions.
duplicate_rows = random.sample(valid_rows, 10000)

# Add 5,000 invalid transactions.
invalid_rows = []

for i in range(1, 5001):
    row = random.choice(valid_rows).copy()
    row[0] = f"BAD{i:07d}"

    if i % 3 == 0:
        row[6] = -1
    elif i % 3 == 1:
        row[1] = "not-a-date"
    else:
        row[7] = -10

    invalid_rows.append(row)

all_rows = valid_rows + duplicate_rows + invalid_rows
random.shuffle(all_rows)

with OUTPUT.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(all_rows)

print(f"Generated file: {OUTPUT}")
print(f"Data rows: {len(all_rows):,}")
print("Expected valid unique transactions: 245,000")

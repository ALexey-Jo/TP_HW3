import csv
import random
import os
import sys

NUM_ROWS = 50


COLUMNS = ["TITLE", "AUTHOR", "PRICE", "YEAR"]
def generate_row():
    titles = ["War and Peace", "1984"]
    authors = ["Leo Tolstoy", "George Orwell"]
    return {
        "TITILE": random.choice(title),
        "AUTHOR": random.choice(authors)
        "PRICE": round(random.uniform(5.99, 29.99), 2),
        "YEAR": random.randint(1868, 1949),
    }

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "data.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

rows = [generate_row() for _ in range(NUM_ROWS)]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)
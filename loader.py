"""
loader.py — reads the CSV file and returns a list of transaction dicts.
"""

import csv
from datetime import datetime


def load_transactions(filepath: str) -> list[dict]:
    transactions = []

    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for i, row in enumerate(reader, start=2):
            try:
                date = datetime.strptime(row["date"].strip(), "%Y-%m-%d")
                description = row["description"].strip()
                amount = float(row["amount"].strip().replace("+", ""))
            except (KeyError, ValueError) as e:
                print(f"Warning: skipping row {i} — {e}")
                continue

            transactions.append({
                "date": date,
                "description": description,
                "amount": amount,
            })

    return transactions
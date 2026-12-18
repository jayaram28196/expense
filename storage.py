"""Save expenses to a CSV file and load them back."""

import csv
import os

FIELDS = ["name", "amount", "category"]


def _parse_amount(text):
    """Turn a CSV amount back into a number, keeping whole numbers as int."""
    try:
        return int(text)
    except ValueError:
        return float(text)


def save_expenses(expenses, path="expenses.csv"):
    """Write a list of expense dicts to a CSV file, replacing its contents."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for e in expenses:
            writer.writerow({field: e[field] for field in FIELDS})


def load_expenses(path="expenses.csv"):
    """Read expenses from a CSV file. Returns an empty list if the file doesn't exist."""
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = set(FIELDS) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path} is missing columns: {', '.join(sorted(missing))}")
        return [
            {
                "name": row["name"],
                "amount": _parse_amount(row["amount"]),
                "category": row["category"],
            }
            for row in reader
        ]

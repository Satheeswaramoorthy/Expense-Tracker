import json
import os

FILE = "data/expenses.json"

def load_expenses():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    os.makedirs("data", exist_ok=True)
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)
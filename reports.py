from storage import load_expenses
from collections import defaultdict

def summary_by_category():
    expenses = load_expenses()
    totals = defaultdict(float)
    for e in expenses:
        totals[e['category']] += e['amount']
    print("\n📊 Spending by Category:")
    for cat, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {cat:15} ₹{total:.2f}")

def monthly_summary():
    expenses = load_expenses()
    totals = defaultdict(float)
    for e in expenses:
        month = e['date'][:7]  # YYYY-MM
        totals[month] += e['amount']
    print("\n📅 Monthly Summary:")
    for month, total in sorted(totals.items()):
        print(f"  {month}   ₹{total:.2f}")
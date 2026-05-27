from expense import Expense
from storage import load_expenses, save_expenses

def add_expense(amount, category, description, date=None):
    expenses = load_expenses()
    exp = Expense(amount, category, description)
    if date:
        exp.date = date
    expenses.append(exp.to_dict())
    save_expenses(expenses)
    print(f"✅ Added: {description} - ₹{amount}")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return
    for e in expenses:
        print(f"[{e['id']}] {e['date']} | {e['category']} | ₹{e['amount']} | {e['description']}")

def delete_expense(expense_id):
    expenses = load_expenses()
    updated = [e for e in expenses if e['id'] != expense_id]
    save_expenses(updated)
    print(f"🗑️ Deleted expense {expense_id}")
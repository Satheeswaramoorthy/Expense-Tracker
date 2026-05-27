from tracker import add_expense, view_expenses, delete_expense
from reports import summary_by_category, monthly_summary

def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete Expense")
        print("4. Category Summary")
        print("5. Monthly Summary")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            amount = float(input("Amount (₹): "))
            category = input("Category (Food/Travel/Bills/etc): ")
            desc = input("Description: ")
            add_expense(amount, category, desc)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            expense_id = input("Enter Expense ID to delete: ")
            delete_expense(expense_id)
        elif choice == "4":
            summary_by_category()
        elif choice == "5":
            monthly_summary()
        elif choice == "6":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
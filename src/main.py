from tracker import add_expense, list_expense, show_total, delete_expense
from storage import load_expenses, save_expenses

expenses = load_expenses()

while True:

    print("\nPersonal Expense Tracker")
    print("1 Add Expense")
    print("2 View Expenses")
    print("3 Total Spending")
    print("4 Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        list_expense(expenses)

    elif choice == "3":
        show_total(expenses)

    elif choice == "4":
        delete_expense(expenses)

    elif choice == "5":
        save_expenses(expenses)
        print("Expenses saved. Goodbye!")
        break

    else:
        print("Invalid choice")
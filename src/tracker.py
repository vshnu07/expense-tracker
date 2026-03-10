from datetime import date
from tabulate import tabulate


def add_expense(expenses):
    amount=input("Enter amount: ")
    category = input("Enter category: ")
    description = input("Enter description: ")

    expense={
        "date":str(date.today()),
        "amount": float(amount),
        "category": category,
        "description": description
    }

    expenses.append(expense)
    print(expenses)

def list_expense(expenses):
    if not expenses:
        print("No expenses found")
        return
    
    rows=[]
    for i, e in enumerate(expenses):
        rows.append([
            i+1,
            e["date"],
            e["amount"],
            e["category"],
            e["description"]
        ])

    print(tabulate(rows,
        headers=["No","Date","Amount","Category","Description"],
        tablefmt="grid"))


def show_total(expenses):

    total=0
    for e in expenses:
        total+=float(e["amount"])

    print("Total spending:", total)


def delete_expense(expenses):

    if not expenses:
        print("No expenses to delete.")
        return

    list_expense(expenses)

    index = int(input("Enter expense number to delete: "))

    if index < 1 or index > len(expenses):
        print("Invalid number")
        return

    removed = expenses.pop(index - 1)

    print("Deleted expense:", removed)

if __name__=="__main__":
   
   expenses=[]
   add_expense(expenses)

   list_expense(expenses)

   show_total(expenses)

   delete_expense(expenses)

import json
from datetime import datetime

FILE = "expenses.json"
INCOME_FILE = "income.json"


def load_data():
    try:
        with open(FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(expenses):
    with open(FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def load_income():
    try:
        with open(INCOME_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_income(incomes):
    with open(INCOME_FILE, "w") as file:
        json.dump(incomes, file, indent=4)


def add_expense(expenses):
    title = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_data(expenses)
    print("Expense added successfully!")


def add_income(income):
    amount = float(input("Enter income amount: ₹"))

    record = {
        "amount": amount,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    income.append(record)
    save_income(income)

    print("Income added successfully!")


def show_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, 1):
        print(
            f"{i}. {expense['title']} | "
            f"₹{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['date']}"
        )


def show_income(incomes):
    if not incomes:
        print("No income found.")
        return

    for i, income in enumerate(incomes, 1):
        print(
            f"{i}. {income['title']} | "
            f"₹{income['amount']:.2f} | "
            f"{income['category']} | "
            f"{income['date']}"
        )


def show_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print(f"Total Expenses: ₹{total:.2f}")


def show_income_total(incomes):
    total = sum(item["amount"] for item in incomes)
    print(f"Total Income: ₹{total:.2f}")


def show_balance(expenses, incomes):
    total_expenses = sum(item["amount"] for item in expenses)
    total_income = sum(item["amount"] for item in incomes)

    balance = total_income - total_expenses

    print(f"Total Income: ₹{total_income:.2f}")
    print(f"Total Expenses: ₹{total_expenses:.2f}")
    print(f"Remaining Balance: ₹{balance:.2f}")


def main():
    expenses = load_data()
    incomes = load_income()

    while True:
        print("\n===== INCOME & EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Add Income")
        print("5. View Income")
        print("6. Total Income")
        print("7. View Balance")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            add_income(incomes)
        elif choice == "5":
            show_income(incomes)
        elif choice == "6":
            show_income_total(incomes)
        elif choice == "7":
            show_balance(expenses, incomes)
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()

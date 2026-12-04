import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def create_file():
    """Create the CSV file with a header if it does not already exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def read_expenses():
    """Return all saved expenses as dictionaries."""
    create_file()
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error) as error:
        print("Could not read expense file:", error)
        return []


def add_expense():
    """Collect and save one expense after validating its amount and date."""
    date_text = input("Date (YYYY-MM-DD; press Enter for today): ").strip()
    if not date_text:
        date_text = datetime.now().strftime("%Y-%m-%d")
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    category = input("Category (Food/Travel/Stationery/Other): ").strip().title()
    description = input("Description: ").strip()
    if not category or not description:
        print("Category and description cannot be empty.")
        return

    try:
        amount = float(input("Amount (₹): ").strip())
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Enter a number, for example 125 or 125.50.")
        return

    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writerow({
                "date": date_text,
                "category": category,
                "description": description,
                "amount": f"{amount:.2f}"
            })
        print("Expense saved successfully.")
    except (OSError, csv.Error) as error:
        print("Could not save expense:", error)


def view_expenses():
    expenses = read_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nDATE        CATEGORY       DESCRIPTION                AMOUNT")
    print("-" * 68)
    for item in expenses:
        try:
            amount = float(item["amount"])
        except (ValueError, KeyError):
            amount = 0.0
        print(f'{item["date"]:<11}{item["category"]:<15}'
              f'{item["description"]:<27}₹{amount:>8.2f}')


def show_summary(budget):
    expenses = read_expenses()
    category_totals = {}
    total = 0.0

    for item in expenses:
        try:
            amount = float(item["amount"])
        except (ValueError, KeyError):
            continue
        total += amount
        category = item.get("category", "Other")
        category_totals[category] = category_totals.get(category, 0.0) + amount

    print(f"\nTotal expenses: ₹{total:.2f}")
    print("Category-wise spending:")
    if category_totals:
        for category, amount in sorted(category_totals.items()):
            print(f"  {category}: ₹{amount:.2f}")
    else:
        print("  No records yet.")

    difference = budget - total
    if difference >= 0:
        print(f"Remaining budget: ₹{difference:.2f}")
        print("Budget status: Within budget")
    else:
        print(f"Over budget by: ₹{abs(difference):.2f}")
        print("Budget status: Overspending")


def main():
    create_file()
    print("=== STUDENT EXPENSE TRACKER ===")
    while True:
        try:
            budget = float(input("\nEnter monthly budget (₹): "))
            if budget < 0:
                print("Budget cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid budget. Enter a number.")

    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Expense summary and budget check")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary(budget)
        elif choice == "4":
            print("Thank you for using Student Expense Tracker.")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()

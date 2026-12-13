"""Simple command-line expense tracker.

Run with:  python expense_tracker.py
Your data is saved in a file called expenses.json next to the script.
"""

import json
from datetime import date
from pathlib import Path

DATA_FILE = Path("expenses.json")


# ---------- Saving and loading ----------

def load_expenses():
    """Read expenses from the JSON file (or return an empty list)."""
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    """Write all expenses to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False)


# ---------- Input helpers ----------

def ask_amount():
    """Keep asking until the user enters a positive number."""
    while True:
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Please enter a number, e.g. 12.50")
            continue
        if amount <= 0:
            print("Amount must be greater than zero.")
            continue
        return amount


def ask_date():
    """Ask for a date in YYYY-MM-DD format. Enter = today."""
    while True:
        text = input("Date (YYYY-MM-DD, Enter for today): ").strip()
        if not text:
            return date.today().isoformat()
        try:
            return date.fromisoformat(text).isoformat()
        except ValueError:
            print("Invalid date. Use the format 2026-12-31.")


# ---------- Menu actions ----------

def add_expense(expenses):
    amount = ask_amount()
    category = input("Category (e.g. food, transport): ").strip().lower() or "other"
    description = input("Description: ").strip()
    when = ask_date()

    expenses.append({
        "date": when,
        "amount": amount,
        "category": category,
        "description": description,
    })
    save_expenses(expenses)
    print("Expense added.")


def list_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    print(f"\n{'#':<4}{'Date':<12}{'Category':<14}{'Amount':>10}  Description")
    print("-" * 60)
    # Sort by date, but remember each expense's original position
    # so that the numbers match what "delete" expects.
    ordered = sorted(enumerate(expenses, start=1), key=lambda pair: pair[1]["date"])
    for number, e in ordered:
        print(f"{number:<4}{e['date']:<12}{e['category']:<14}{e['amount']:>10.2f}  {e['description']}")
    print("-" * 60)
    print(f"{'Total':<30}{sum(e['amount'] for e in expenses):>10.2f}")


def show_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    by_category = {}
    by_month = {}
    for e in expenses:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
        month = e["date"][:7]  # "2026-12"
        by_month[month] = by_month.get(month, 0) + e["amount"]

    total = sum(by_category.values())

    print("\nSpending by category")
    print("-" * 40)
    for category, amount in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
        print(f"{category:<16}{amount:>10.2f}  ({amount / total:.0%})")

    print("\nSpending by month")
    print("-" * 40)
    for month, amount in sorted(by_month.items()):
        print(f"{month:<16}{amount:>10.2f}")

    print(f"\nOverall total: {total:.2f}")


def delete_expense(expenses):
    list_expenses(expenses)
    if not expenses:
        return
    try:
        number = int(input("\nNumber of the expense to delete (0 to cancel): "))
    except ValueError:
        print("Please enter a number.")
        return
    if number == 0:
        return
    if 1 <= number <= len(expenses):
        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['description'] or removed['category']} ({removed['amount']:.2f})")
    else:
        print("No expense with that number.")


# ---------- Main program ----------

def main():
    expenses = load_expenses()

    actions = {
        "1": ("Add expense", add_expense),
        "2": ("List expenses", list_expenses),
        "3": ("Summary", show_summary),
        "4": ("Delete expense", delete_expense),
    }

    while True:
        print("\n=== Expense Tracker ===")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("5. Quit")

        choice = input("Choose an option: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice][1](expenses)
        else:
            print("Please choose 1-5.")


if __name__ == "__main__":
    main()
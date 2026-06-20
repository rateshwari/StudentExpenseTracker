expenses = [
    {"date": "2026-06-10", "amount": 120, "category": "Food"},
    {"date": "2026-06-11", "amount": 50, "category": "Travel"},
    {"date": "2026-06-12", "amount": 300, "category": "Recharge"}
]

budget = 0

valid_categories = ["Food", "Travel", "Recharge", "Other"]


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        amount = float(input("Enter amount: ₹"))
    except ValueError:
        print("Invalid amount. Please enter numbers only.\n")
        return

    category = input(
        "Enter category (Food/Travel/Recharge/Other): "
    ).title()

    if category not in valid_categories:
        print("Invalid category.\n")
        return

    expenses.append({
        "date": date,
        "amount": amount,
        "category": category
    })

    print("Expense added successfully.\n")


def view_expenses():
    print("\n========== EXPENSES ==========")
    print(f"{'Date':<15}{'Amount':<12}{'Category'}")
    print("-" * 35)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"₹{expense['amount']:<11}"
            f"{expense['category']}"
        )

    print()


def total_spending():
    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Amount Spent: ₹{total}\n")


def highest_category():
    category_totals = {}

    for expense in expenses:
        category = expense["category"]

        category_totals[category] = (
            category_totals.get(category, 0)
            + expense["amount"]
        )

    highest = max(category_totals, key=category_totals.get)

    print("\nHighest Spending Category")
    print("-------------------------")
    print(f"{highest}: ₹{category_totals[highest]}\n")


def category_summary():
    category_totals = {}

    for expense in expenses:
        category = expense["category"]

        category_totals[category] = (
            category_totals.get(category, 0)
            + expense["amount"]
        )

    print("\nExpense Summary")
    print("----------------")

    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount}")

    print()


def set_budget():
    global budget

    try:
        budget = float(input("Enter monthly budget: ₹"))
        print("Budget set successfully.\n")
    except ValueError:
        print("Invalid amount.\n")


def check_budget():
    total = sum(expense["amount"] for expense in expenses)

    if budget == 0:
        print("No budget set.\n")
        return

    used_percentage = (total / budget) * 100

    print(f"\nBudget: ₹{budget}")
    print(f"Spent: ₹{total}")
    print(f"Used: {used_percentage:.1f}%")

    if total > budget:
        print(
            f"WARNING! Budget exceeded by ₹{total - budget}"
        )
    else:
        print(
            f"Remaining Budget: ₹{budget - total}"
        )

    print()


while True:
    print("===================================")
    print("   STUDENT EXPENSE TRACKER")
    print("===================================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Highest Spending Category")
    print("5. Expense Summary")
    print("6. Set Monthly Budget")
    print("7. Check Budget")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_spending()

    elif choice == "4":
        highest_category()

    elif choice == "5":
        category_summary()

    elif choice == "6":
        set_budget()

    elif choice == "7":
        check_budget()

    elif choice == "8":
        print("\nThank you for using Student Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.\n")
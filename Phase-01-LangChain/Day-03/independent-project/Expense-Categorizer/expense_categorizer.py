expenses = [
    {
        "description": "Lunch",
        "amount": 250,
        "category": "Food"
    },
    {
        "description": "Metro",
        "amount": 100,
        "category": "Travel"
    }
]

CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Other"]

def add_expense(expenses,description,amount,category):

    if not description or not description.strip():
        raise ValueError("Description cannot be empty!")

    if not isinstance(amount,(int,float)) or isinstance(amount,bool):
        raise ValueError("Amount must be a number")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if category not in CATEGORIES:
        raise ValueError("invalid expense Category!")

    expense = {
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    return expense

def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

def calculate_category_totals(expenses):

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += amount

    return category_totals

def calculate_average(expenses):

    if not expenses:
        return 0

    return calculate_total(expenses) / len(expenses)


def generate_report(expenses):

    print("\n========== EXPENSE REPORT ==========")

    if not expenses:
        print("No expenses recorded.")
        return

    print("\nIndividual Expenses:")

    for expense in expenses:
        print(
            f"{expense['description']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']:.2f}"
        )

    print("\nCategory-wise Summary:")

    category_totals = calculate_category_totals(expenses)

    for category, total in category_totals.items():
        print(f"{category}: ₹{total:.2f}")

    print("\nFinancial Summary:")
    print(f"Total: ₹{calculate_total(expenses):.2f}")
    print(f"Average: ₹{calculate_average(expenses):.2f}")

    print("====================================")
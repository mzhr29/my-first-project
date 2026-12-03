# Expense tracker

# dictionary with categories and list of expenses
expenses = {
    "Food": [],
    "Utilities": [],
    "Entertainment": [],
    "Transportation": [],
    "Healthcare": []
}


def add_expense(category, amount):
    # check category first
    if category not in expenses:
        print("Invalid category. Choose from:", list(expenses.keys()))
        return
    # check amount is a number
    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    expenses[category].append(amount)
    print("Added", amount, "to", category)


def category_total(category):
    if category not in expenses:
        print("Invalid category. Choose from:", list(expenses.keys()))
        return
    total = sum(expenses[category])
    print("Total for", category + ":", total)


def show_averages():
    all_total = 0
    for category in expenses:
        items = expenses[category]
        total = sum(items)
        all_total = all_total + total
        if len(items) > 0:
            average = total / len(items)
        else:
            average = 0
        print(category, "- total:", total, "average:", round(average, 2))
    print("Total of all categories:", all_total)


while True:
    command = input("Enter command (add, total, average, exit): ").strip().lower()

    if command == "exit":
        print("Bye!")
        break
    elif command == "add":
        cat = input("Category: ").strip().title()
        amt = input("Amount: ")
        add_expense(cat, amt)
    elif command == "total":
        cat = input("Category: ").strip().title()
        category_total(cat)
    elif command == "average":
        show_averages()
    else:
        print("Invalid command.")

# PROJECT REQUIREMENTS – EXPENSE TRACKING SYSTEM

# * 1. DATA STORAGE
# - Create a list called expenses
# - Each expense is stored as a dictionary with:
#   -> amount
#   -> category
#   -> description

# ------------------------------------------------------------

# * 2. ADD EXPENSE FUNCTION

# - add_expense(amount, category, description)

# FUNCTION SHOULD:
# - Validate that amount > 0
# - Raise ValueError if invalid
# - Create expense dictionary
# - Append to expenses list
# - Return the created expense

# ------------------------------------------------------------

# * 3. TOTAL EXPENSE CALCULATION

# - calculate_total_expenses()

# FUNCTION SHOULD:
# - Loop through all expenses
# - Calculate total amount
# - Return total

# ------------------------------------------------------------

# * 4. TOTAL BY CATEGORY

# - calculate_total_by_category(category)

# FUNCTION SHOULD:
# - Loop through expenses
# - Filter by category
# - Calculate total for that category
# - Return total

# ------------------------------------------------------------

# * 5. SHOW EXPENSES

# - show_expenses()

# FUNCTION SHOULD:
# - Display all stored expenses clearly

# ------------------------------------------------------------

# * 6. TESTING

# Test the system with:
# - Multiple valid expenses
# - At least one invalid expense

# FOR EACH TEST:
# - Add expenses
# - Print total expenses
# - Print total by category
# - Display all expenses


expenses = []


def add_expense(amount, category, description):
    if amount <= 0:
        raise ValueError("Invalid Amount")

    expense_dict = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense_dict)
    return expense_dict


def calculate_total_expense():
    total = 0
    for e in expenses:
        total += e['amount']
    return total


def calculate_total_by_category(category):
    total = 0
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            total += expense['amount']

    return total


def show_expenses():
    if not expenses:
        print("No expenses recorded")
        return

    print("\nAll Expenses:")
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['category']} - "
            f"{expense['description']} : ${expense['amount']} - "
        )


# * =============== TESTING ===================
def run_tests():
    try:
        add_expense(50, "Food", "Groceries")
        add_expense(20, "Transport", "Taxi")
        add_expense(100, "Food", "Restaurant")
        add_expense(0, "Entertainment", "Cinema")  # Invalid example

    except ValueError as error:
        print("Error:", error)

    print("\nTotal Expenses:", calculate_total_expense())
    print("Total Food Expenses:", calculate_total_by_category("Food"))

    show_expenses()


run_tests()

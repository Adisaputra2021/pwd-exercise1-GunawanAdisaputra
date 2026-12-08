"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]


def show_expenses(expenses):
    print("Expense List:")
    for item in expenses:
        print(f"- {item['category']}: Rp {item['amount']:,}")


def calculate_total(expenses):
    return sum(item["amount"] for item in expenses)


def highest_expense(expenses):
    return max(expenses, key=lambda item: item["amount"])


# Calling all functions and displaying their outputs
show_expenses(expenses)

total = calculate_total(expenses)
print(f"\nTotal Expense: Rp {total:,}")

highest = highest_expense(expenses)
print(f"Highest Expense: {highest['category']} (Rp {highest['amount']:,})")
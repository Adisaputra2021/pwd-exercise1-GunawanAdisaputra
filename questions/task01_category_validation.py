"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below

# Define the list of valid expense categories
valid_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

# Ask the user to enter an expense category
category = input("Enter an expense category: ").strip()

# Validate the category and display the appropriate message
if category in valid_categories:
  print("Category accepted.")
else:
  print("Invalid category!")
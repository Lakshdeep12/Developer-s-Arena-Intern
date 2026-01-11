import csv
import os
from src.expense import Expense

def save_expenses(expenses, filename='data/expenses.csv'):
    """Save list of Expense objects to CSV file."""
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Date', 'Category', 'Amount', 'Description'])
        for expense in expenses:
            writer.writerow([expense.date, expense.category, expense.amount, expense.description])

def load_expenses(filename='data/expenses.csv'):
    """Load expenses from CSV file and return list of Expense objects."""
    expenses = []
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header
            for row in reader:
                if len(row) == 4:
                    try:
                        expense = Expense(row[2], row[1], row[0], row[3])
                        expenses.append(expense)
                    except ValueError:
                        pass  # Skip invalid rows
    return expenses

def save_budgets(budgets, filename='data/budgets.csv'):
    """Save budgets dict to CSV."""
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Category', 'Budget'])
        for cat, amt in budgets.items():
            writer.writerow([cat, amt])

def load_budgets(filename='data/budgets.csv'):
    """Load budgets from CSV."""
    budgets = {}
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader, None)
            for row in reader:
                if len(row) == 2:
                    try:
                        budgets[row[0]] = float(row[1])
                    except ValueError:
                        pass
    return budgets

def backup_data(filename='data/expenses.csv', backup_filename='data/expenses_backup.csv'):
    """Create a backup of the expenses file."""
    if os.path.exists(filename):
        with open(filename, 'r') as src, open(backup_filename, 'w') as dst:
            dst.write(src.read())
        print("Data backed up successfully.")
    else:
        print("No data file to backup.")

def restore_data(backup_filename='data/expenses_backup.csv', filename='data/expenses.csv'):
    """Restore expenses from backup file."""
    if os.path.exists(backup_filename):
        with open(backup_filename, 'r') as src, open(filename, 'w') as dst:
            dst.write(src.read())
        print("Data restored successfully.")
    else:
        print("No backup file found.")
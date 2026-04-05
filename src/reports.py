from collections import defaultdict
from datetime import datetime
import os

def generate_summary_report(expenses):
    """Generate overall summary report."""
    if not expenses:
        return "No expenses to report."

    total = sum(e.amount for e in expenses)
    average = total / len(expenses)
    category_totals = defaultdict(float)
    for e in expenses:
        category_totals[e.category] += e.amount

    report = "==========================================\n"
    report += "     EXPENSE SUMMARY REPORT\n"
    report += "==========================================\n"
    report += f"Total Expenses: ₹{total:.2f}\n"
    report += f"Average Expense: ₹{average:.2f}\n"
    report += f"Number of Expenses: {len(expenses)}\n\n"
    report += "Category-wise Breakdown:\n"
    for cat, amt in sorted(category_totals.items()):
        report += f"  {cat}: ₹{amt:.2f}\n"
    report += "==========================================\n"
    return report

def generate_budget_report(expenses, budgets):
    """Generate budget vs actual report."""
    category_totals = defaultdict(float)
    for e in expenses:
        category_totals[e.category] += e.amount

    report = "==========================================\n"
    report += "     BUDGET VS ACTUAL REPORT\n"
    report += "==========================================\n"
    for cat in ['Food', 'Transport', 'Entertainment', 'Shopping', 'Other']:
        budget = budgets.get(cat, 0)
        actual = category_totals.get(cat, 0)
        status = "Under Budget" if actual <= budget else "Over Budget"
        report += f"{cat}:\n"
        report += f"  Budget: ₹{budget:.2f}\n"
        report += f"  Actual: ₹{actual:.2f}\n"
        report += f"  Status: {status}\n\n"
    report += "==========================================\n"
    return report

def generate_monthly_report(expenses, year_month):
    """Generate report for a specific month (YYYY-MM)."""
    monthly_expenses = [e for e in expenses if e.date.startswith(year_month)]
    if not monthly_expenses:
        return f"No expenses found for {year_month}."

    total = sum(e.amount for e in monthly_expenses)
    average = total / len(monthly_expenses)
    category_totals = defaultdict(float)
    for e in monthly_expenses:
        category_totals[e.category] += e.amount

    report = "==========================================\n"
    report += f"     MONTHLY REPORT: {year_month}\n"
    report += "==========================================\n"
    report += f"Total Expenses: ₹{total:.2f}\n"
    report += f"Average Expense: ₹{average:.2f}\n"
    report += f"Number of Expenses: {len(monthly_expenses)}\n\n"
    report += "Category-wise Breakdown:\n"
    for cat, amt in sorted(category_totals.items()):
        report += f"  {cat}: ₹{amt:.2f}\n"
    report += "==========================================\n"
    return report

def save_report(report, filename):
    """Save report to file in reports folder."""
    os.makedirs('reports', exist_ok=True)
    with open(f'reports/{filename}', 'w') as f:
        f.write(report)
    print(f"Report saved to reports/{filename}")

def generate_chart(expenses):
    """Generate a simple text-based bar chart of category expenses."""
    category_totals = defaultdict(float)
    for e in expenses:
        category_totals[e.category] += e.amount

    max_amt = max(category_totals.values()) if category_totals else 0
    chart = "Category Expense Chart:\n"
    for cat, amt in sorted(category_totals.items()):
        bar = '*' * int((amt / max_amt) * 20) if max_amt > 0 else ''
        chart += f"{cat:15}: {bar} ₹{amt:.2f}\n"
    return chart

def search_expenses(expenses, query):
    """Search expenses by description or category."""
    query_lower = query.lower()
    results = []
    for e in expenses:
        if query_lower in e.description.lower() or query_lower in e.category.lower():
            results.append(e)
    return results
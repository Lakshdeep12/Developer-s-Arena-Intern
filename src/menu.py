from src.expense import Expense
from src.file_manager import save_expenses, load_expenses, backup_data, restore_data, save_budgets, load_budgets
from src.reports import generate_summary_report, generate_monthly_report, save_report, search_expenses, generate_budget_report, generate_chart
from src.utils import validate_amount, validate_date, validate_category, get_user_input, clear_screen

def display_menu():
    """Display the main menu."""
    print("==========================================")
    print("     PERSONAL FINANCE MANAGER")
    print("==========================================")
    print("\nMAIN MENU:")
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. View Category-wise Summary")
    print("4. Generate Monthly Report")
    print("5. Search Expenses")
    print("6. Backup Data")
    print("7. Set Budget")
    print("8. View Budget Report")
    print("9. View Expense Chart")
    print("10. Exit")
    print()

def add_expense(expenses):
    """Add a new expense."""
    print("ADD NEW EXPENSE:")
    amount = get_user_input("Enter amount: ", validate_amount)
    category = get_user_input("Enter category (Food/Transport/Entertainment/Shopping/Other): ", validate_category)
    date = get_user_input("Enter date (YYYY-MM-DD): ", validate_date)
    description = input("Enter description: ").strip()
    
    expense = Expense(amount, category, date, description)
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added successfully!")
    input("Press Enter to continue...")

def view_all_expenses(expenses):
    """View all expenses."""
    if not expenses:
        print("No expenses found.")
    else:
        print("ALL EXPENSES:")
        for i, e in enumerate(expenses, 1):
            print(f"{i}. {e}")
    input("Press Enter to continue...")

def view_category_summary(expenses):
    """View category-wise summary."""
    report = generate_summary_report(expenses)
    print(report)
    input("Press Enter to continue...")

def generate_monthly_report_menu(expenses):
    """Generate monthly report."""
    year_month = get_user_input("Enter month (YYYY-MM): ", lambda x: len(x)==7 and x[4]=='-' and x[:4].isdigit() and x[5:].isdigit())
    report = generate_monthly_report(expenses, year_month)
    print(report)
    save_option = input("Save report to file? (y/n): ").lower()
    if save_option == 'y':
        filename = f"monthly_report_{year_month}.txt"
        save_report(report, filename)
    input("Press Enter to continue...")

def search_expenses_menu(expenses):
    """Search expenses."""
    query = input("Enter search query (description or category): ").strip()
    results = search_expenses(expenses, query)
    if not results:
        print("No matching expenses found.")
    else:
        print("SEARCH RESULTS:")
        for e in results:
            print(e)
    input("Press Enter to continue...")

def backup_data_menu():
    """Backup data."""
    backup_data()
    input("Press Enter to continue...")

def set_budget(budgets):
    """Set budget for categories."""
    print("SET BUDGET:")
    for cat in ['Food', 'Transport', 'Entertainment', 'Shopping', 'Other']:
        current = budgets.get(cat, 0)
        print(f"Current budget for {cat}: ₹{current:.2f}")
        amount = get_user_input(f"Enter new budget for {cat} (or press Enter to keep current): ", lambda x: x == '' or validate_amount(x) is not None)
        if amount:
            budgets[cat] = validate_amount(amount) if amount else current
        else:
            budgets[cat] = current
    save_budgets(budgets)
    print("Budgets updated successfully!")
    input("Press Enter to continue...")

def view_budget_report(expenses, budgets):
    """View budget vs actual."""
    report = generate_budget_report(expenses, budgets)
    print(report)
    input("Press Enter to continue...")

def view_expense_chart(expenses):
    """View expense chart."""
    chart = generate_chart(expenses)
    print(chart)
    input("Press Enter to continue...")

def main_menu():
    """Main menu loop."""
    expenses = load_expenses()
    budgets = load_budgets()
    while True:
        clear_screen()
        display_menu()
        choice = input("Enter your choice (1-10): ").strip()
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_all_expenses(expenses)
        elif choice == '3':
            view_category_summary(expenses)
        elif choice == '4':
            generate_monthly_report_menu(expenses)
        elif choice == '5':
            search_expenses_menu(expenses)
        elif choice == '6':
            backup_data_menu()
        elif choice == '7':
            set_budget(budgets)
        elif choice == '8':
            view_budget_report(expenses, budgets)
        elif choice == '9':
            view_expense_chart(expenses)
        elif choice == '10':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")
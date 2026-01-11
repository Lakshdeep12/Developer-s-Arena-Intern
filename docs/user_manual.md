# User Manual - Personal Finance Manager

## Introduction
The Personal Finance Manager is a command-line application designed to help you track and manage your personal expenses effectively.

## Getting Started

### Starting the Application
1. Open your command line interface
2. Navigate to the project directory
3. Run: `python main.py`
4. The main menu will appear

## Main Menu Options

### 1. Add New Expense
- **Purpose**: Record a new expense
- **Steps**:
  1. Enter the amount (e.g., 25.50)
  2. Select category: Food, Transport, Entertainment, Shopping, or Other
  3. Enter date in YYYY-MM-DD format (e.g., 2024-01-15)
  4. Add a description (optional)

### 2. View All Expenses
- **Purpose**: Display all recorded expenses
- **Output**: List of all expenses with dates, categories, amounts, and descriptions

### 3. View Category-wise Summary
- **Purpose**: See spending breakdown by category
- **Output**: Total amount spent in each category

### 4. Generate Monthly Report
- **Purpose**: Create detailed monthly expense analysis
- **Output**: Monthly totals and averages saved to reports/ directory

### 5. Search Expenses
- **Purpose**: Find specific expenses
- **Steps**:
  1. Enter search term (description or category)
  2. View matching results

### 6. Backup Data
- **Purpose**: Create a backup of your expense data
- **Output**: Backup file created in data/ directory

### 7. Set Budget
- **Purpose**: Establish spending limits
- **Steps**:
  1. Select category
  2. Enter budget amount

### 8. View Budget Report
- **Purpose**: Compare actual spending vs budgets
- **Output**: Budget status for each category

### 9. View Expense Chart
- **Purpose**: Visualize expense data
- **Output**: Text-based chart representation

### 10. Exit
- **Purpose**: Close the application

## Data Management

### File Locations
- **Expense Data**: `data/expenses.csv`
- **Budget Data**: `data/budgets.csv`
- **Reports**: `reports/` directory

### Data Format
Expenses are stored in CSV format with columns:
- Date
- Category
- Amount
- Description

## Tips and Best Practices

1. **Regular Entry**: Enter expenses as soon as possible for accuracy
2. **Consistent Categories**: Use the same category names for similar expenses
3. **Backup Regularly**: Use the backup feature to protect your data
4. **Review Reports**: Check monthly reports to understand spending patterns
5. **Set Realistic Budgets**: Use budget reports to adjust spending limits

## Keyboard Shortcuts
- Use Enter to proceed through menus
- Type menu numbers directly (1-10)
- Use Ctrl+C to exit forcefully if needed
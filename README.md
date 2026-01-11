# Personal Finance Manager

## Project Overview

A comprehensive personal finance management system built with Python. This CLI application helps users track expenses, generate reports, and analyze spending patterns. The project aims to provide an easy-to-use tool for personal financial management with features like expense categorization, budgeting, data persistence, and reporting.

### Goals and Objectives
- Provide a simple command-line interface for expense tracking
- Enable categorization and reporting of expenses
- Ensure data persistence and backup functionality
- Implement input validation and error handling
- Allow budget setting and monitoring

## Features

- **Expense Tracking**: Add, view, and manage personal expenses
- **Categorization**: Organize expenses by categories (Food, Transport, Entertainment, Shopping, Other)
- **Data Persistence**: Store expenses in CSV format
- **Reports**: Generate summary and monthly reports with totals and averages
- **Search**: Find expenses by description or category
- **Backup & Restore**: Backup and restore expense data
- **Budgeting**: Set budgets for categories and generate budget reports
- **Charts**: Visualize expense data
- **Error Handling**: Comprehensive input validation and error handling

## Project Structure

```
├── main.py              # Main program entry point
├── requirements.txt     # Python dependencies
├── src/                 # Source code directory
│   ├── expense.py       # Expense class definition
│   ├── file_manager.py  # CSV read/write operations
│   ├── menu.py          # Command-line interface
│   ├── reports.py       # Report generation functions
│   └── utils.py         # Utility functions and validation
├── data/                # Sample data and user data
│   └── expenses.csv     # Expense data file
├── docs/                # Documentation and user guide
├── tests/               # Unit tests
├── screenshots/         # Application screenshots
└── README.md            # This file
```

## Installation Guide

### Prerequisites
- Python 3.6 or higher
- Windows/Linux/Mac OS

### Step-by-Step Installation

1. **Clone or Download the Repository**
   ```
   git clone https://github.com/Lakshdeep12/Developer-s-Arena-Intern.git
   cd Developer-s-Arena-Intern
   ```

2. **Install Dependencies**
   ```
   pip install -r requirements.txt
   ```
   Note: This project uses only standard library modules, so no external packages are required.

3. **Run the Application**
   ```
   python main.py
   ```

## User Manual

### Getting Started
Run `python main.py` to start the Personal Finance Manager. You'll see the main menu with 10 options.

### Menu Options

1. **Add New Expense**
   - Enter amount (numeric)
   - Select category from: Food, Transport, Entertainment, Shopping, Other
   - Enter date in YYYY-MM-DD format
   - Add description

2. **View All Expenses**
   - Displays all recorded expenses with index numbers

3. **View Category-wise Summary**
   - Shows total spending per category

4. **Generate Monthly Report**
   - Creates a detailed monthly expense report

5. **Search Expenses**
   - Search by description or category keywords

6. **Backup Data**
   - Creates a backup of current expense data

7. **Set Budget**
   - Set spending limits for categories

8. **View Budget Report**
   - Compare actual spending against budgets

9. **View Expense Chart**
   - Generate visual representation of expenses

10. **Exit**
    - Quit the application

### Data Storage
- Expenses are stored in `data/expenses.csv`
- Budgets are stored in `data/budgets.csv`
- Reports are saved in the `reports/` directory

## Code Explanation

### Architecture
The application follows a modular design with separation of concerns:

- **main.py**: Entry point, initializes the menu system
- **src/menu.py**: Handles user interface and menu navigation
- **src/expense.py**: Defines the Expense data class
- **src/file_manager.py**: Manages CSV file operations for data persistence
- **src/reports.py**: Contains functions for generating various reports
- **src/utils.py**: Provides validation and utility functions

### Key Classes and Functions

#### Expense Class
```python
class Expense:
    def __init__(self, amount, category, date, description):
        # Initializes expense with validation
```

#### File Operations
- `save_expenses()`: Writes expense list to CSV
- `load_expenses()`: Reads expenses from CSV
- `backup_data()`: Creates data backup
- `restore_data()`: Restores from backup

#### Report Generation
- `generate_summary_report()`: Category-wise totals
- `generate_monthly_report()`: Monthly breakdown
- `generate_budget_report()`: Budget vs actual comparison

### Algorithms and Data Structures
- **Data Storage**: CSV format for simplicity and portability
- **Expense Storage**: List of Expense objects in memory
- **Reporting**: Dictionary-based aggregation using `collections.defaultdict`
- **Validation**: Regular expressions for date and amount validation

## Troubleshooting Guide

### Common Issues

1. **Import Errors**
   - Ensure you're running from the project root directory
   - Check that all files are in the correct locations
   - Verify Python path includes the src directory

2. **File Not Found Errors**
   - Ensure `data/` directory exists
   - Check file permissions for CSV files
   - Run the application from the project root

3. **Invalid Input Errors**
   - Amounts must be positive numbers
   - Dates must be in YYYY-MM-DD format
   - Categories must match predefined options

4. **Chart Generation Issues**
   - Ensure matplotlib is installed (if used)
   - Check display capabilities for CLI environment

### Error Messages
- "Invalid amount": Enter a positive number
- "Invalid date": Use YYYY-MM-DD format
- "Invalid category": Choose from Food/Transport/Entertainment/Shopping/Other

## Testing Evidence

### Test Cases

1. **Expense Addition**
   - Input: amount=50.0, category="Food", date="2024-01-01", description="Lunch"
   - Expected: Expense added successfully, saved to CSV

2. **Invalid Amount**
   - Input: amount="-10"
   - Expected: Error message, expense not added

3. **Category Summary**
   - Input: Multiple expenses across categories
   - Expected: Correct totals per category

4. **File Persistence**
   - Add expense, restart application
   - Expected: Expense data persists between sessions

### Validation Examples
- Date validation uses regex pattern for YYYY-MM-DD
- Amount validation checks for numeric and positive values
- Category validation ensures predefined options only

## Visual Documentation

Screenshots of the application in action are available in the `screenshots/` directory, including:
- Main menu interface
- Expense addition process
- Report generation output
- Chart visualization

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.
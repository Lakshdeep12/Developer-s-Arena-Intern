# Unit Tests for Personal Finance Manager

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.expense import Expense
from src.utils import validate_amount, validate_date, validate_category

def test_expense_creation():
    """Test Expense class initialization"""
    expense = Expense(50.0, "Food", "2024-01-01", "Lunch")
    assert expense.amount == 50.0
    assert expense.category == "Food"
    assert expense.date == "2024-01-01"
    assert expense.description == "Lunch"
    print("✓ Expense creation test passed")

def test_validation_functions():
    """Test input validation functions"""
    # Amount validation
    assert validate_amount("50.0") == 50.0
    assert validate_amount("-10") is None
    assert validate_amount("invalid") is None

    # Date validation
    assert validate_date("2024-01-01") == True
    assert validate_date("invalid-date") == False

    # Category validation
    assert validate_category("Food") == True
    assert validate_category("Invalid") == False

    print("✓ Validation tests passed")

def test_expense_string_representation():
    """Test Expense string output"""
    expense = Expense(25.50, "Transport", "2024-01-15", "Bus fare")
    expected = "2024-01-15 | Transport: ₹25.5 - Bus fare"
    assert str(expense) == expected
    print("✓ String representation test passed")

if __name__ == "__main__":
    print("Running unit tests...")
    test_expense_creation()
    test_validation_functions()
    test_expense_string_representation()
    print("All tests passed! ✅")
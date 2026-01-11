import re
from datetime import datetime

def validate_amount(amount_str):
    """Validate and return float amount, or None if invalid."""
    try:
        amount = float(amount_str)
        if amount > 0:
            return amount
    except ValueError:
        pass
    return None

def validate_date(date_str):
    """Validate date in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_category(category):
    """Validate category against allowed list."""
    allowed = ['Food', 'Transport', 'Entertainment', 'Shopping', 'Other']
    return category in allowed

def get_user_input(prompt, validator=None):
    """Get user input with optional validation."""
    while True:
        user_input = input(prompt).strip()
        if validator:
            if validator(user_input):
                return user_input
            else:
                print("Invalid input. Please try again.")
        else:
            return user_input

def clear_screen():
    """Clear the console screen."""
    print("\n" * 50)  # Simple way to clear
# Troubleshooting Guide - Personal Finance Manager

## Common Issues and Solutions

### Application Won't Start

**Problem**: `python main.py` fails to run
**Possible Causes**:
1. Python not installed
2. Wrong Python version (< 3.6)
3. Running from wrong directory
4. Missing files

**Solutions**:
1. Install Python 3.6+ from python.org
2. Check version: `python --version`
3. Ensure you're in the project root directory
4. Verify all files exist: `dir` (Windows) or `ls` (Linux/Mac)

### Import Errors

**Problem**: `ModuleNotFoundError` or `ImportError`
**Solutions**:
1. Run from project root: `python main.py`
2. Check file locations in `src/` directory
3. Ensure no syntax errors in imported modules
4. Check Python path: `python -c "import sys; print(sys.path)"`

### File Not Found Errors

**Problem**: CSV files not found
**Solutions**:
1. Create `data/` directory if missing
2. Check file permissions
3. Ensure relative paths are correct
4. Run application from project root

### Data Not Saving

**Problem**: Expenses disappear after restart
**Solutions**:
1. Check write permissions on `data/` directory
2. Verify CSV file creation
3. Check for disk space issues
4. Look for error messages during save operations

### Invalid Input Errors

**Problem**: Application rejects valid input
**Error Messages**:
- "Invalid amount"
- "Invalid date"
- "Invalid category"

**Solutions**:
1. **Amount**: Must be positive number (e.g., 25.50)
2. **Date**: Must be YYYY-MM-DD format (e.g., 2024-01-15)
3. **Category**: Must be exactly: Food, Transport, Entertainment, Shopping, Other

### Chart Display Issues

**Problem**: Charts don't display properly
**Solutions**:
1. Ensure terminal supports Unicode characters
2. Check terminal width (minimum 80 characters)
3. On Windows, try different terminal (PowerShell, CMD)
4. Charts are text-based, no graphics required

### Backup/Restore Problems

**Problem**: Backup or restore operations fail
**Solutions**:
1. Check available disk space
2. Verify backup file creation in `data/` directory
3. Ensure backup files aren't corrupted
4. Check file permissions for backup operations

## Error Message Reference

| Error Message | Cause | Solution |
|---------------|-------|----------|
| `ModuleNotFoundError` | Import path issue | Run from project root |
| `FileNotFoundError` | Missing data directory | Create `data/` folder |
| `PermissionError` | File access denied | Check directory permissions |
| `ValueError` | Invalid input format | Check input requirements |
| `ZeroDivisionError` | No data for calculations | Add some expenses first |

## Performance Issues

**Problem**: Application runs slowly
**Solutions**:
1. Limit number of expenses (CSV parsing)
2. Close other applications
3. Check available RAM
4. Consider data cleanup

## Platform-Specific Issues

### Windows
- Use `python` instead of `python3`
- Ensure `.py` files are associated with Python
- Check PATH environment variable

### Linux/Mac
- Use `python3` if `python` points to Python 2
- Check executable permissions: `chmod +x main.py`
- Install python3 if missing

## Getting Help

If issues persist:
1. Check the README.md for setup instructions
2. Verify all files are present and uncorrupted
3. Try running with sample data
4. Check Python version compatibility
5. Review error messages carefully

## Debug Mode

For advanced troubleshooting, you can add debug prints:
1. Edit `src/utils.py` to enable verbose logging
2. Check console output for detailed error information
3. Verify data flow between functions
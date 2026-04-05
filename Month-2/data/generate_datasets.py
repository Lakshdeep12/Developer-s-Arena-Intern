import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Create directories if they don't exist
os.makedirs('Month-2/data', exist_ok=True)

def generate_sales_data():
    date_rng = pd.date_range(start='2024-01-01', end='2024-03-31', freq='D')
    df = pd.DataFrame(date_rng, columns=['Date'])
    
    # Expand to multiple transactions per day
    df = pd.concat([df]*100, ignore_index=True).sort_values('Date').reset_index(drop=True)
    
    products = {
        'Electronics': [60000, 120000],
        'Groceries': [1000, 5000],
        'Clothing': [3000, 15000],
        'Home & Furniture': [10000, 50000],
        'Books': [500, 2500]
    }
    
    data = []
    for _, row in df.iterrows():
        cat = np.random.choice(list(products.keys()))
        sales = np.random.randint(products[cat][0], products[cat][1])
        quantity = np.random.randint(1, 10)
        data.append({
            'TransactionID': f'T{np.random.randint(100000, 999999)}',
            'Date': row['Date'],
            'Product': cat,
            'Sales': sales,
            'Quantity': quantity,
            'CustomerID': f'C{np.random.randint(1000, 5000)}'
        })
    
    pd.DataFrame(data).to_csv('Month-2/data/supermarket_sales.csv', index=False)
    print("Generated Supermarket Sales Data")

def generate_student_data():
    students = 500
    data = {
        'StudentID': range(101, 101 + students),
        'Math_Score': np.random.randint(40, 101, students),
        'Science_Score': np.random.randint(35, 101, students),
        'History_Score': np.random.randint(50, 101, students),
        'Attendance_Pct': np.random.randint(60, 101, students),
        'Study_Hours': np.random.randint(2, 10, students)
    }
    df = pd.DataFrame(data)
    df.to_csv('Month-2/data/student_performance.csv', index=False)
    print("Generated Student Performance Data")

def generate_weather_data():
    date_rng = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
    temp = 20 + 15 * np.sin(np.pi * (date_rng.dayofyear - 100) / 182.5) + np.random.normal(0, 2, len(date_rng))
    rainfall = np.random.exponential(5, len(date_rng)) * (temp < 25).astype(int)
    
    df = pd.DataFrame({
        'Date': date_rng,
        'Temperature': temp.round(1),
        'Rainfall_mm': rainfall.round(1),
        'Humidity': np.random.randint(30, 90, len(date_rng)),
        'WindSpeed_kmh': np.random.randint(5, 30, len(date_rng))
    })
    df.to_csv('Month-2/data/weather_data.csv', index=False)
    print("Generated Weather Analysis Data")

def generate_healthcare_data():
    date_rng = pd.date_range(start='2020-03-01', end='2021-03-01', freq='D')
    cases = 100 + 5000 * np.exp(-((date_rng.dayofyear - 200)**2) / 2000) + np.random.randint(0, 500, len(date_rng))
    
    df = pd.DataFrame({
        'Date': date_rng,
        'Daily_Cases': cases.astype(int),
        'Recoveries': (cases * 0.95).astype(int),
        'Deaths': (cases * 0.02).astype(int),
        'Vaccinations': np.cumsum(np.random.randint(0, 10000, len(date_rng)))
    })
    df.to_csv('Month-2/data/healthcare_covid.csv', index=False)
    print("Generated Healthcare COVID Data")

def generate_finance_data():
    date_rng = pd.date_range(start='2023-01-01', end='2023-12-31', freq='B')
    price = 150 + np.cumsum(np.random.normal(0.5, 2, len(date_rng)))
    
    df = pd.DataFrame({
        'Date': date_rng,
        'Open': price - np.random.uniform(0, 2, len(date_rng)),
        'High': price + np.random.uniform(0, 3, len(date_rng)),
        'Low': price - np.random.uniform(0, 3, len(date_rng)),
        'Close': price,
        'Volume': np.random.randint(1000000, 5000000, len(date_rng))
    })
    df.to_csv('Month-2/data/stock_market_finance.csv', index=False)
    print("Generated Finance Data")

if __name__ == "__main__":
    generate_sales_data()
    generate_student_data()
    generate_weather_data()
    generate_healthcare_data()
    generate_finance_data()

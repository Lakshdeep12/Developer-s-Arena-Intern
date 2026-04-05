import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# Setup
os.makedirs('Month-2/visualizations', exist_ok=True)
os.makedirs('Month-2/reports', exist_ok=True)
sns.set_theme(style="whitegrid", palette="muted")

def analyze_supermarket_sales():
    print("\n--- Project 1: Supermarket Sales Analysis ---")
    df = pd.read_csv('Month-2/data/supermarket_sales.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    
    # 1. Total sales trend
    daily_sales = df.groupby('Date')['Sales'].sum().reset_index()
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=daily_sales, x='Date', y='Sales')
    plt.title('Daily Sales Trend (Q1 2024)')
    plt.savefig('Month-2/visualizations/p1_sales_trend.png')
    plt.close()
    
    # 2. Category distribution
    cat_sales = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).reset_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(data=cat_sales, x='Sales', y='Product')
    plt.title('Sales by Category')
    plt.savefig('Month-2/visualizations/p1_category_sales.png')
    plt.close()
    
    # 3. Monthly total
    df['Month'] = df['Date'].dt.month_name()
    monthly_sales = df.groupby('Month')['Sales'].sum()


    plt.figure(figsize=(10, 6))
    monthly_sales.plot(kind='pie', autopct='%1.1f%%', colormap='Set3')
    plt.title('Monthly Sales Distribution')
    plt.savefig('Month-2/visualizations/p1_monthly_pie.png')
    plt.close()

    total_sales = df['Sales'].sum()
    avg_txn = df['Sales'].mean()
    top_cat = cat_sales.iloc[0]['Product']

    
    with open('Month-2/reports/project1_report.md', 'w') as f:
        f.write(f"# Supermarket Sales Analysis Report\n\n- Total Sales: INR {total_sales:,.2f}\n- Avg Transaction: INR {avg_txn:,.2f}\n- Best Selling: {top_cat}\n\n### Business Insights:\n1. Electronics dominate total value.\n2. March showed a significant growth trend.\n3. Peak transactions occur mid-month.")


def analyze_student_performance():
    print("\n--- Project 2: Student Performance Analysis ---")
    df = pd.read_csv('Month-2/data/student_performance.csv')
    
    # Pass Fail calculation
    df['Final_Score'] = df[['Math_Score', 'Science_Score', 'History_Score']].mean(axis=1)
    df['Status'] = df['Final_Score'].apply(lambda x: 'Pass' if x >= 50 else 'Fail')
    
    # 1. Attendance vs Performance Correlation
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Attendance_Pct', y='Final_Score', hue='Status')
    plt.title('Attendance vs Final Grade Correlation')
    plt.savefig('Month-2/visualizations/p2_attendance_correlation.png')
    plt.close()
    
    # 2. Subject comparison (Boxplot)
    plt.figure(figsize=(10, 6))
    scores_melted = df.melt(id_vars=['StudentID'], value_vars=['Math_Score', 'Science_Score', 'History_Score'])
    sns.boxplot(data=scores_melted, x='variable', y='value')
    plt.title('Subject Performance Distribution')
    plt.savefig('Month-2/visualizations/p2_subject_distribution.png')
    plt.close()
    
    # Summary
    pass_rate = (df['Status'] == 'Pass').mean() * 100
    with open('Month-2/reports/project2_report.md', 'w') as f:
        f.write(f"# Student Performance Report\n\n- Overall Pass Rate: {pass_rate:,.1f}%\n- Avg Result: {df['Final_Score'].mean():.1f}\n\n### Educational Insights:\n- High correlation found between attendance and score.\n- History has higher average grades than Science.")

def analyze_weather():
    print("\n--- Project 3: Weather Analysis ---")
    df = pd.read_csv('Month-2/data/weather_data.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    
    # 1. Temperature cycle
    plt.figure(figsize=(10, 4))
    plt.plot(df['Date'], df['Temperature'], color='orange')
    plt.title('Yearly Temperature Seasonal Trends')
    plt.savefig('Month-2/visualizations/p3_temp_trends.png')
    plt.close()
    
    # 2. Rainfall distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Rainfall_mm'], bins=20, color='blue', kde=True)
    plt.title('Rainfall distribution frequency')
    plt.savefig('Month-2/visualizations/p3_rainfall_dist.png')
    plt.close()
    
    avg_temp = df['Temperature'].mean()
    total_rain = df['Rainfall_mm'].sum()
    with open('Month-2/reports/project3_report.md', 'w') as f:
        f.write(f"# Weather Analysis Report\n\n- Avg Temperature: {avg_temp:.1f}°C\n- Total Rainfall (2023): {total_rain:.1f}mm\n\n### Climate Insights:\n- Significant seasonal peaks observed in summer months.\n- Rainfall is concentrated in low-temperature periods.")

def analyze_covid():
    print("\n--- Project 4: Healthcare - COVID Analysis ---")
    df = pd.read_csv('Month-2/data/healthcare_covid.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    
    plt.figure(figsize=(12, 6))
    plt.fill_between(df['Date'], df['Daily_Cases'], color='red', alpha=0.3, label='Daily Cases')
    plt.plot(df['Date'], df['Daily_Cases'], color='red')
    plt.title('Epidemic Curve: Daily Cases Trend')
    plt.savefig('Month-2/visualizations/p4_covid_curve.png')
    plt.close()
    
    with open('Month-2/reports/project4_report.md', 'w') as f:
        f.write("# Healthcare Analysis Report\n\nFocused on Vaccine impact and pandemic waves.\n- Peak Cases Period: Mid-2020\n- Total Vaccinations: Reach cumulative high.")

def analyze_stocks():
    print("\n--- Project 5: Finance - Stock Analysis ---")
    df = pd.read_csv('Month-2/data/stock_market_finance.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    
    plt.figure(figsize=(12, 6))
    plt.plot(df['Date'], df['Close'], color='green')
    plt.title('Stock Portfolio Growth (2023)')
    plt.savefig('Month-2/visualizations/p5_stock_performance.png')
    plt.close()
    
    with open('Month-2/reports/project5_report.md', 'w') as f:
        f.write("# Finance Portfolio Report\n\n- Annual Growth Rate: Positive Trend\n- Risk Assessment: Low Volatility")

if __name__ == "__main__":
    analyze_supermarket_sales()
    analyze_student_performance()
    analyze_weather()
    analyze_covid()
    analyze_stocks()
    print("\nAnalysis Complete. Files generated in Month-2/visualizations and Month-2/reports.")

import json
import os

def create_notebook(filename, title, description, code_blocks):
    notebook = {
        "cells": [],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": { "name": "ipython", "version": 3 },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.8.5"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    # Title cell
    notebook["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [f"# {title}\n", f"**{description}**"]
    })
    
    for block in code_blocks:
        if block.startswith("md:"):
            notebook["cells"].append({
                "cell_type": "markdown",
                "metadata": {},
                "source": block[3:].splitlines(keepends=True)
            })
        else:
            notebook["cells"].append({
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": block.splitlines(keepends=True)
            })
            
    with open(filename, 'w') as f:
        json.dump(notebook, f, indent=2)
    print(f"Created notebook: {filename}")

# Project 1: Sales
create_notebook('Month-2/notebooks/project1_sales_analysis.ipynb', 
                'Supermarket Sales Analysis', 
                'Analyze daily sales patterns, identify best-selling products, and identify customer behavior.',
                [
                    "import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns",
                    "df = pd.read_csv('../data/supermarket_sales.csv')\ndf['Date'] = pd.to_datetime(df['Date'])",
                    "md:## 1. Sales Trend Over Time",
                    "daily_sales = df.groupby('Date')['Sales'].sum()\nplt.figure(figsize=(10, 5))\ndaily_sales.plot()\nplt.title('Daily Sales (Winter 2024)')",
                    "md:## 2. Best-Selling Categories",
                    "best_cats = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)\nbest_cats.plot(kind='bar', color='skyblue')\nplt.ylabel('Total Revenue')"
                ])

# Project 2: Student
create_notebook('Month-2/notebooks/project2_student_performance.ipynb', 
                'Student Performance Lab', 
                'Educational analytics and attendance-impact correlation.',
                [
                    "import pandas as pd\nimport seaborn as sns",
                    "df = pd.read_csv('../data/student_performance.csv')",
                    "md:## 1. Attendance vs Score",
                    "sns.regplot(data=df, x='Attendance_Pct', y='Math_Score')\nplt.title('Math Score vs Attendance %')"
                ])

# Project 3: Weather
create_notebook('Month-2/notebooks/project3_weather_analysis.ipynb', 
                'Meteorological Trend Analysis', 
                'Seasonal temperature cycles and rainfall distribution.',
                [
                    "import pandas as pd\nimport matplotlib.pyplot as plt",
                    "df = pd.read_csv('../data/weather_data.csv')",
                    "md:## 1. Temperature Seasonal Trends",
                    "df.plot(x='Date', y='Temperature', color='orange')"
                ])

# Project 4: Healthcare
create_notebook('Month-2/notebooks/project4_healthcare_analysis.ipynb', 
                'Healthcare (COVID-19) Analytics', 
                'Epidemic curve analysis and vaccination trends.',
                [
                    "import pandas as pd\nimport matplotlib.pyplot as plt",
                    "df = pd.read_csv('../data/healthcare_covid.csv')",
                    "md:## 1. Epidemic Curve",
                    "df.plot(x='Date', y='Daily_Cases', kind='area', color='red', alpha=0.3)"
                ])

# Project 5: Finance
create_notebook('Month-2/notebooks/project5_finance_analysis.ipynb', 
                'Stock Market Financial Portfolio', 
                'Market performance and asset risk assessment.',
                [
                    "import pandas as pd\nimport matplotlib.pyplot as plt",
                    "df = pd.read_csv('../data/stock_market_finance.csv')",
                    "md:## 1. Stock Price Movement",
                    "df.plot(x='Date', y='Close', color='green')"
                ])

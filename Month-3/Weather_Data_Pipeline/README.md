# Complete Weather Data Pipeline System

## Project Overview
This project is an end-to-end data engineering pipeline that extracts weather data from the OpenWeatherMap API, transforms it through cleaning and processing, loads it into a local SQLite database, and provides automated reporting and monitoring. 

## Features
- **API Integration**: Fetches real-time weather data from OpenWeatherMap.
- **ETL Pipeline**: Extracts data, validates bounds/types, and loads it securely into a relational database.
- **Automated Scheduling**: Runs pipeline and reporting periodically.
- **Database**: 3 normalized tables (cities, weather_data).
- **Reporting**: Automated summary text generation.

## Setup Instructions
1. Install requirements: `pip install -r requirements.txt`
2. Configure your OpenWeatherMap API key in a `.env` file or directly in `config/config.py`.
3. Run the scheduler: `python src/scheduler.py`
4. For manual pipeline execution: `python -c "from src.etl_pipeline import run_etl_pipeline; run_etl_pipeline()"`
5. For checking monitor stats: `python src/monitor.py`

## Architecture overview
- **src/api_client.py**: Communicates with the external API to extract raw data.
- **src/validators.py**: Performs data quality checks.
- **src/database.py**: Handles database connection, setup, and data insertion into SQLite.
- **src/etl_pipeline.py**: Orchestrates the Extract, Transform/Validate, Load operations.
- **src/scheduler.py**: Schedules jobs at automated intervals.

## Dependencies
- python 3.9+
- requests
- pandas
- schedule

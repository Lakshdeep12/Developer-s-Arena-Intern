# Technical Documentation

## Architecture Overview
The pipeline follows a modular setup, abstracting different functionalities.
- **Extract**: Handled via `src/api_client.py` using Python `requests`.
- **Transform/Data Quality**: Evaluated via `src/validators.py` which checks logical bounding limits (like temperature and humidity boundaries).
- **Load**: `src/database.py` takes validated data and uses `sqlite3` to persist the data to the `weather_data.db`.

## Database Schema
The database uses two normalized tables mapping a one-to-many relationship:
1. **cities**: Stores static geographical/identifier data (`city_id`, `city_name`, `country`, etc.).
2. **weather_data**: Stores timeseries data referencing `cities(city_id)`. Includes temperature, humidity, pressure, and weather_condition flags.

## API Integration Guide
- **Source**: OpenWeatherMap API endpoint (`/data/2.5/weather`).
- **Authentication**: Set an environment variable `OPENWEATHERMAP_API_KEY`.
- **Error Handling**: Uses `response.raise_for_status()` to abort gracefully if quota exceeded or 404 occurs.

## ETL Workflow Explanation
1. **Scheduler** wakes up and executes `run_etl_pipeline()`.
2. Pipeline iterates over pre-configured cities.
3. Fetch data dynamically.
4. Pass through `validators.validate_weather_data()`. If invalid or null, it skips the record and logs the error.
5. If valid, uses `database.insert_weather_record()` to run `INSERT` safely with parameterized queries to prevent injection.

## Troubleshooting Guide
- **Database missing?**: Running `src/scheduler.py` or manually calling `run_etl_pipeline()` invokes `setup_database()` which initializes schema if lacking.
- **API not returning?**: Verify your API key in the configuration. Check the `logs/` directory for 401 Unauthorized details.

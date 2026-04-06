import sqlite3
import os
from config.config import DATABASE_PATH

def get_connection():
    """Establish and return a database connection."""
    conn = sqlite3.connect(DATABASE_PATH)
    # Enable fetching rows as dictionaries
    conn.row_factory = sqlite3.Row
    return conn

def setup_database():
    """Initialize the database schema."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create cities table
    cursor.execute('''CREATE TABLE IF NOT EXISTS cities (
                        city_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        city_name TEXT UNIQUE NOT NULL,
                        country TEXT,
                        latitude REAL,
                        longitude REAL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )''')
    
    # Create weather_data table
    cursor.execute('''CREATE TABLE IF NOT EXISTS weather_data (
                        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        city_id INTEGER,
                        timestamp TIMESTAMP,
                        temperature_c REAL,
                        humidity INTEGER,
                        pressure_hpa REAL,
                        wind_speed_mps REAL,
                        weather_condition TEXT,
                        FOREIGN KEY (city_id) REFERENCES cities (city_id)
                    )''')
                    
    # Insert initial cities if they don't exist
    from config.config import CITIES_TO_TRACK
    for city in CITIES_TO_TRACK:
        cursor.execute('INSERT OR IGNORE INTO cities (city_name) VALUES (?)', (city,))
        
    conn.commit()
    conn.close()

def insert_weather_record(data):
    """Insert a weather record into the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Get city_id
        cursor.execute("SELECT city_id FROM cities WHERE city_name = ?", (data['city'],))
        row = cursor.fetchone()
        if not row:
            cursor.execute("INSERT INTO cities (city_name) VALUES (?)", (data['city'],))
            city_id = cursor.lastrowid
        else:
            city_id = row['city_id']
            
        cursor.execute('''INSERT INTO weather_data 
                          (city_id, timestamp, temperature_c, humidity, pressure_hpa, wind_speed_mps, weather_condition)
                          VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                       (city_id, data['timestamp'], data['temperature'], data['humidity'], 
                        data['pressure'], data['wind_speed'], data['condition']))
        conn.commit()
    except Exception as e:
        print(f"Error inserting data into database: {e}")
        conn.rollback()
    finally:
        conn.close()

import os
from datetime import datetime
import pandas as pd
from config.config import REPORTS_DIR, DATABASE_PATH
import sqlite3
import logging

logger = logging.getLogger(__name__)

# Ensure reports directory exists
os.makedirs(REPORTS_DIR, exist_ok=True)

def generate_report():
    """Generate summary reports from the database."""
    logger.info("Generating weather reports...")
    
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        
        # Query latest weather for all cities
        query = '''
            SELECT c.city_name, w.temperature_c, w.humidity, w.condition, w.timestamp
            FROM weather_data w
            JOIN cities c ON w.city_id = c.city_id
            WHERE w.timestamp = (
                SELECT MAX(timestamp) 
                FROM weather_data 
                WHERE city_id = w.city_id
            )
        '''
        
        df = pd.read_sql_query(query, conn)
        
        report_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        report_file = os.path.join(REPORTS_DIR, f'weather_summary_{report_time}.txt')
        
        with open(report_file, 'w') as f:
            f.write("WEATHER DATA PIPELINE SYSTEM\n")
            f.write("=============================\n\n")
            f.write(f"⏰ Generated At: {datetime.now()}\n")
            f.write(f"📈 Cities Tracked: {len(df)}\n\n")
            f.write("🌤️ CURRENT WEATHER SNAPSHOT:\n")
            f.write("---------------------------------\n")
            
            for _, row in df.iterrows():
                f.write(f"📍 {row['city_name']}: {row['temperature_c']}°C, {row['humidity']}% humidity, {row['condition']}\n")
                
        logger.info(f"Report generated successfully: {report_file}")
        
    except Exception as e:
        logger.error(f"Error generating report: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

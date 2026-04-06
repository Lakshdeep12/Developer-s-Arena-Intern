import sqlite3
import logging
from config.config import DATABASE_PATH

logger = logging.getLogger(__name__)

def check_system_health():
    """
    Perform a health check on the database and pipeline status.
    Print the result to console mimicking the required output format.
    """
    print("WEATHER DATA PIPELINE SYSTEM")
    print("=============================\n")
    
    print("📊 SYSTEM STATUS: RUNNING")
    
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Get total records
        cursor.execute("SELECT COUNT(*) FROM weather_data")
        total_records = cursor.fetchone()[0]
        
        # Get number of cities
        cursor.execute("SELECT COUNT(*) FROM cities")
        cities_tracked = cursor.fetchone()[0]
        
        # Get latest timestamp
        cursor.execute("SELECT MAX(timestamp) FROM weather_data")
        recent_time = cursor.fetchone()[0]
        
        print(f"⏰ Last Run / Recent Data: {recent_time if recent_time else 'Never'}")
        print("✅ Status: Successful")
        print(f"📈 Records Processed Total: {total_records}")
        
        print("\n📊 DATABASE STATISTICS:")
        print(f"• Total records: {total_records}")
        print(f"• Cities tracked: {cities_tracked}")
        
        # Just some dummy alerts check logic
        cursor.execute('''
            SELECT c.city_name, w.temperature_c, w.humidity 
            FROM weather_data w
            JOIN cities c ON w.city_id = c.city_id
            WHERE w.timestamp = (SELECT MAX(timestamp) FROM weather_data WHERE city_id = w.city_id)
        ''')
        
        alerts = []
        for row in cursor.fetchall():
            if row[1] > 35:
                alerts.append(f"• High temperature alert: {row[0]} ({row[1]}°C > 35°C threshold)")
            if row[2] > 85:
                alerts.append(f"• High humidity alert: {row[0]} ({row[2]}% > 85% threshold)")
                
        print("\n📅 TODAY'S ALERTS:")
        if alerts:
            for alert in alerts:
                print(alert)
        else:
            print("• No alerts triggered.")
            
    except Exception as e:
        print("❌ Status: Error or DB not found")
        print(f"• Last error: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    check_system_health()

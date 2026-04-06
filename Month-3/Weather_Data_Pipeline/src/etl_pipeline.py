import logging
from config.config import CITIES_TO_TRACK
from src.api_client import fetch_weather_data
from src.validators import validate_weather_data
from src.database import insert_weather_record, setup_database

logger = logging.getLogger(__name__)

def run_etl_pipeline():
    """
    Execute the ETL pipeline for all tracked cities.
    """
    logger.info("Starting ETL pipeline...")
    
    # Ensure DB is setup
    setup_database()
    
    success_count = 0
    total_count = len(CITIES_TO_TRACK)
    
    for city in CITIES_TO_TRACK:
        logger.info(f"Processing data for {city}...")
        
        # EXTRACT
        data = fetch_weather_data(city)
        
        # TRANSFORM / VALIDATE
        if validate_weather_data(data):
            # LOAD
            insert_weather_record(data)
            success_count += 1
            logger.info(f"Successfully loaded data for {city}")
        else:
            logger.warning(f"Failed to validate or extract data for {city}")
            
    logger.info(f"ETL pipeline completed. Successful records: {success_count}/{total_count}")
    return success_count, total_count

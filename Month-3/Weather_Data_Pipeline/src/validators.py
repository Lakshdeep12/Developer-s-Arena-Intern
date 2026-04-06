import logging

logger = logging.getLogger(__name__)

def validate_weather_data(data):
    """
    Validate the extracted weather data.
    Returns True if valid, False otherwise.
    """
    if not data:
        return False
        
    required_keys = ['city', 'timestamp', 'temperature', 'humidity', 'pressure', 'wind_speed', 'condition']
    
    # Check if all keys exist
    for key in required_keys:
        if key not in data:
            logger.error(f"Validation Error: Missing key '{key}' in data for {data.get('city', 'Unknown')}")
            return False
            
    # Check logical ranges
    try:
        # Temperature on Earth shouldn't be excessively low or high (using reasonable bounds)
        if not (-89 <= data['temperature'] <= 60):
            logger.warning(f"Validation Warning: Extreme temperature {data['temperature']} for {data['city']}")
            
        # Humidity must be 0-100
        if not (0 <= data['humidity'] <= 100):
            logger.error(f"Validation Error: Invalid humidity {data['humidity']} for {data['city']}")
            return False
            
        # Pressure usually between 870 and 1085 hPa
        if not (870 <= data['pressure'] <= 1085):
            logger.warning(f"Validation Warning: Unusual pressure {data['pressure']} for {data['city']}")
            
        # Wind speed must be positive
        if data['wind_speed'] < 0:
            logger.error(f"Validation Error: Negative wind speed {data['wind_speed']} for {data['city']}")
            return False
            
    except TypeError as e:
        logger.error(f"Validation Error: Data type mismatch for {data['city']}: {e}")
        return False
        
    return True

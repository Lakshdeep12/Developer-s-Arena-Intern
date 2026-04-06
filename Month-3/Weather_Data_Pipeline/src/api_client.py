import requests
from datetime import datetime
import logging

from config.config import API_KEY, BASE_URL

logger = logging.getLogger(__name__)

def fetch_weather_data(city):
    """Fetch current weather data for a given city from OpenWeatherMap API."""
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        return {
            'city': city,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'temperature': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],
            'wind_speed': data['wind']['speed'],
            'condition': data['weather'][0]['description']
        }
    except requests.exceptions.RequestException as e:
        logger.error(f"API Error fetching data for {city}: {e}")
        return None

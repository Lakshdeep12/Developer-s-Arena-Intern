import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
API_KEY = os.getenv('OPENWEATHERMAP_API_KEY', 'your_mock_api_key_if_none')
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# Database Configuration
DATABASE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'weather_data.db')

# Cities to track
CITIES_TO_TRACK = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Chennai",
    "Kolkata"
]

# Paths
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reports')
LOGS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')

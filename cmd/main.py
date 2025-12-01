from dotenv import load_dotenv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from weather.api import WeatherApiClient

if __name__ == "__main__":
    load_dotenv()
    weather_client = WeatherApiClient()
    print(weather_client.get_weather_by_city("New York"))
    

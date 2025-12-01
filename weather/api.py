from datetime import datetime, timezone
import json
import os
from collections import defaultdict
from typing import Dict

import requests

from weather import weather
from weather.weather import WeatherRecord


class WeatherApiClient:
    # Define constants for Open Weather API
    GEOLOCATION_API_ROUTE = "http://api.openweathermap.org/geo/1.0/direct"
    WEATHER_API_ROUTE = "https://api.openweathermap.org/data/2.5/weather"
    DEFAULT_UNIT = "imperial"
    
    api_key: str | None

    # Initialize api route, finding in .env
    def __init__(self) -> None:
        self.api_key = os.environ.get("WEATHER_API_KEY", None)
        
    
    def get_weather_by_city(self, city_name: str) -> WeatherRecord:        
        if city_name == "":
            raise ValueError("city name is empty")
        
        if self.api_key is None:
            raise ValueError("api key not set up")
        
        # Call Geocoding API to return the latitudes and longitudes
         
        lat, lon = "", ""
        geocoding_params: Dict[str, str] = defaultdict(str)
        geocoding_params["q"] = city_name
        geocoding_params["limit"] = "1" # default to 1 for simple operations
        geocoding_params["appid"] = str(self.api_key)
        
        try: 
            geocoding_response = requests.get(url = self.GEOLOCATION_API_ROUTE, 
                params = geocoding_params,
                timeout = 10
            )
            geocoding_response.raise_for_status()
            content = json.loads(geocoding_response.content)
            lat = content[0]["lat"]
            lon = content[0]["lon"]
        except requests.Timeout:
            raise SystemError("Request timed out")
        except requests.RequestException as e:
            raise e
        
        # Call Current Weather API to return weather data 
        
        weather_params: Dict[str, str] = defaultdict(str)
        weather_params["lat"] = lat
        weather_params["lon"] = lon
        weather_params["appid"] = str(self.api_key)
        weather_params["units"] = self.DEFAULT_UNIT
        
        try:
            response = requests.get(url = self.WEATHER_API_ROUTE,
                params = weather_params,
                timeout = 10
            )
            response.raise_for_status()
            
            content = json.loads(response.content)
            
            weather_record = WeatherRecord(
                city=city_name,
                temperature=content["main"]["temp"],
                humidity=content["main"]["humidity"],
                description=content["weather"][0]["description"],
                timestamp=datetime.fromtimestamp(content["dt"], timezone.utc),
                wind_speed=content["wind"]["speed"]
            )
            
            return weather_record
        except requests.Timeout:
            raise SystemError("Request timed out")
        except requests.RequestException as e:
            raise e
        

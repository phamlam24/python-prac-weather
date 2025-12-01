from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class WeatherRecord:
    city: str
    temperature: float
    humidity: float
    description: str
    timestamp: datetime
    wind_speed: Optional[float] = None

# @dataclass
# class WeatherStatistics:
    
    
def to_fahrenheit(value: float) -> float:
    return 32 + value * 9 / 5
    
def to_celsius(value: float) -> float:
    return value * 5 / 9 - 32
    
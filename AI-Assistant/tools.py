from datetime import datetime
import requests


def get_current_time():
    """
    Returns the current time in a human-readable format.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_current_weather(city:str="Gondia"):
    """
    Fetches the current weather for a given city using the OpenWeatherMap API.
    
    Args:
        city (str): The name of the city to fetch weather for.
    """
    res = requests.get(f"https://wttr.in/{city}?format=%C+%t")    
    return res.text


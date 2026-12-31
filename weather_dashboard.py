import requests
import matplotlib.pyplot as plt

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

class LocationNotFoundError(Exception):
    """Raised when no city matches the search."""
    pass

def find_location(city_name):
    """Looks up a city and returns its information (name, latitude, longitude...)."""
    params = {"name": city_name, "count": 1}
    response = requests.get(GEOCODING_URL, params=params)
    response = requests.get(GEOCODING_URL, params=params, timeout=10)
    data = response.json()

    results = data.get("results")
    if not results:
        raise LocationNotFoundError(f"No city found matching '{city_name}'.")
    return results[0]

def get_forecast(latitude, longitude):
    """Gets the current weather for a location."""
    params = {"latitude": latitude, "longitude": longitude, "current": "temperature_2m,relative_humidity_2m,wind_speed_10m", "timezone": "auto", "daily": "temperature_2m_max,temperature_2m_min", "forecast_days": 7,}
    response = requests.get(FORECAST_URL, params=params)
    response = requests.get(FORECAST_URL, params=params, timeout=10)
    return response.json()


# Try it out
def show_weather(city_name):
    city = find_location(city_name)
    weather = get_forecast(city["latitude"], city["longitude"])
    
    current = weather["current"]
    print(f"Weather in {city['name']}, {city['country']}")
    print(f"  Temperature: {current['temperature_2m']}°C")
    print(f"  Humidity:    {current['relative_humidity_2m']}%")
    print(f"  Wind:        {current['wind_speed_10m']} km/h")
    
    daily = weather["daily"]
    print()
    print("7-day forecast:")
    for i in range(len(daily["time"])):
        day = daily["time"][i]
        high = daily["temperature_2m_max"][i]
        low = daily["temperature_2m_min"][i]
        print(f"  {day}   High: {high}°C   Low: {low}°C")
    
    show_chart(city["name"], daily)
    
def show_chart(city_name, daily):
    days = daily["time"]
    highs = daily["temperature_2m_max"]
    lows = daily["temperature_2m_min"]
    
    plt.plot(days, highs, marker="o", label="High")
    plt.plot(days, lows, marker="o", label="Low")
    
    plt.title(f"7-Day Forecast for {city_name}")
    plt.xlabel("Day")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.show()    
    
def main():
    print("Weather Dashboard (type q to quit)")

    while True:
        city_name = input("\nEnter a city: ")

        if city_name == "q":
            print("Goodbye!")
            break

        try:
            show_weather(city_name)
        except LocationNotFoundError as error:
            print("Error:", error)
        except requests.exceptions.RequestException:
            print("Error: Could not connect to the weather service. Check your internet connection.")        

main()
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

def find_location(city_name):
    """Looks up a city and returns its information (name, latitude, longitude...)."""
    params = {"name": city_name, "count": 1}
    response = requests.get(GEOCODING_URL, params=params)
    data = response.json()
    return data["results"][0]

# Try it out
city = find_location("Toronto")
print(city["name"], city["latitude"], city["longitude"])
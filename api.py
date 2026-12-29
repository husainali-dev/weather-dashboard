import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"


class LocationNotFoundError(Exception):
    """Raised when no city matches the search."""
    pass


def find_location(city_name):
    """Looks up a city and returns its information (name, latitude, longitude...)."""
    params = {"name": city_name, "count": 1}
    response = requests.get(GEOCODING_URL, params=params)
    data = response.json()

    results = data.get("results")
    if not results:
        raise LocationNotFoundError(f"No city found matching '{city_name}'.")
    return results[0]


# Try it out
try:
    city = find_location("Toronwadat")
    print(city["name"], city["latitude"], city["longitude"])
except LocationNotFoundError as error:
    print("Error:", error)
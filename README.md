# Weather Dashboard

A Python command-line app that shows the **current weather** and a **7-day forecast** for any city, using live data from the free [Open-Meteo](https://open-meteo.com/) API. It also draws a forecast chart with matplotlib.

## Features

- Search for any city by name
- Current temperature, humidity and wind speed
- 7-day forecast with daily highs and lows
- Forecast chart showing the highs and lows
- Keeps asking for cities until you type `q`
- Friendly error messages for unknown cities and no internet connection

## How It Works

1. `find_location()` sends the city name to the Open-Meteo Geocoding API and gets back its latitude and longitude.
2. `get_forecast()` sends those coordinates to the Open-Meteo Forecast API and gets back the weather as JSON.
3. `show_weather()` prints the current weather and the 7-day forecast.
4. `show_chart()` draws the highs and lows with matplotlib.

## Setup

Requires Python 3. No API key is needed.

```
python -m pip install -r requirements.txt
```

## Usage

```
python weather_dashboard.py
```

Then type a city name, or `q` to quit.

## Example Output

```
Weather in Ottawa, Canada
  Temperature: -2.3°C
  Humidity:    64%
  Wind:        10.7 km/h

7-day forecast:
  2026-12-30   High: -1.2°C   Low: -6.4°C
  2026-12-31   High: -2.1°C   Low: -8.3°C
  ...
```

## Built With

- Python
- [requests](https://pypi.org/project/requests/) for calling the API
- [matplotlib](https://matplotlib.org/) for the chart
- [Open-Meteo API](https://open-meteo.com/) for weather data
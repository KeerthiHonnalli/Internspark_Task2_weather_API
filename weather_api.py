import requests

API_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather(city):
    # Get city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(geo_url, params=params)
    response.raise_for_status()

    data = response.json()

    if "results" not in data:
        print("City not found.")
        return

    locations = data["results"]

    location = next(
    (place for place in locations if place.get("country_code") == "IN"),
    locations[0]
)

    latitude = location["latitude"]
    longitude = location["longitude"]
    city_name = location["name"]
    country = location.get("country", "")

    # Get current weather
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto"
    }

    weather_response = requests.get(API_URL, params=weather_params)
    weather_response.raise_for_status()

    weather = weather_response.json()
    current = weather["current"]

    print("\n===== Weather Information =====")
    print(f"City       : {city_name}")
    print(f"Country    : {country}")
    print(f"Temperature: {current['temperature_2m']} °C")
    print(f"Humidity   : {current['relative_humidity_2m']} %")
    print(f"Wind Speed : {current['wind_speed_10m']} km/h")


print("===== Weather API Application =====")

city = input("Enter city name: ")

try:
    get_weather(city)
except requests.exceptions.RequestException as error:
    print("Network/API error:", error)
except Exception as error:
    print("Error:", error)
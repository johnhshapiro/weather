import requests

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"


def get_coordinates(city_name: str):
    """Fetch up to 100 possible matches for a city using Open-Meteo's geocoding API."""
    params = {"name": city_name, "count": 100}
    response = requests.get(GEOCODE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        results = data.get("results", [])
        # Only keep results where feature_code contains 'PPL'
        return [loc for loc in results if "PPL" in loc.get("feature_code", "")]
    else:
        print("Error fetching coordinates:", response.status_code)
        return []


def get_weather(latitude: float, longitude: float):
    """Fetch current weather for given coordinates using Open-Meteo."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true"
    }
    response = requests.get(WEATHER_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        weather = data.get("current_weather", {})
        if weather:
            temperature = weather.get("temperature")
            windspeed = weather.get("windspeed")
            return f"{temperature}°C, wind {windspeed} km/h"
        else:
            return "No weather data available."
    else:
        return f"Error fetching weather: {response.status_code}"


def main():
    city = input("Enter a city name: ")
    results = get_coordinates(city)

    if not results:
        print(f"No populated places found for '{city}'")
        return

    # Show all matches (without feature code)
    print("\nMatches found:")
    for idx, loc in enumerate(results, start=1):
        name = loc["name"]
        country = loc.get("country", "")
        admin1 = loc.get("admin1", "")
        print(f"{idx}. {name}, {admin1}, {country}")

    # Ask user to select one
    try:
        choice = int(input("Select a location (number): "))
        location = results[choice - 1]
    except (ValueError, IndexError):
        print("Invalid selection")
        return

    lat, lon = location["latitude"], location["longitude"]
    name, country = location["name"], location.get("country", "")
    print(f"\nLocation: {name}, {country} (lat={lat}, lon={lon})")

    weather = get_weather(lat, lon)
    print(f"Current Weather: {weather}")


if __name__ == "__main__":
    main()

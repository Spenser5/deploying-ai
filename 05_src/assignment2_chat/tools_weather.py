import requests
from urllib.parse import quote
from langchain.tools import tool

BASE_URL = "https://goweather.xyz/weather"

@tool
def get_weather(city: str) -> str:
    """
    Calls the simple weather API (robertoduessmann/weather-api)
    to fetch current weather and short forecast for a given city.
    Fixes 404 issues by URL-encoding the city, adding a User-Agent header,
    and capitalizing city names properly.
    """

    # Capitalize first letter of each word (Toronto, New York, San Francisco)
    city_fixed = " ".join([w.capitalize() for w in city.strip().split()])
    city_encoded = quote(city_fixed)
    url = f"{BASE_URL}/{city_encoded}"

    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.HTTPError as e:
        return f"Could not fetch weather for '{city}'. Error: {e}"
    except requests.exceptions.RequestException as e:
        return f"Could not fetch weather for '{city}'. Error: {e}"
    except Exception as e:
        return f"Unexpected error fetching weather for '{city}': {e}"

    if not data or "temperature" not in data:
        return f"No weather data found for '{city}'."

    temp = data.get("temperature", "N/A")
    wind = data.get("wind", "N/A")
    desc = data.get("description", "No description")

    forecast = data.get("forecast", [])
    forecast_text = ""
    if forecast and isinstance(forecast, list):
        parts = []
        for day_info in forecast:
            day = day_info.get("day", "?")
            t = day_info.get("temperature", "")
            w = day_info.get("wind", "")
            parts.append(f"Day {day}: {t}, wind {w}")
        forecast_text = "\nForecast:\n" + "\n".join(parts)

    result = (
        f"Weather in {city_fixed}:\n"
        f"Current: {desc}, {temp}, wind {wind}.\n"
        f"{forecast_text}"
    )

    print(f"weather tool CALLED for {city_fixed}")
    return result
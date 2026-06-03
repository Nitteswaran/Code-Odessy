# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 183: The Weather Oracle
# MODULE: Web Lab | TOPIC: requests, API Keys, JSON Parsing
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your Python terminal app shows real weather forecasts — not guesses.
# Most serious APIs require a key to track usage and prevent abuse.
# OpenWeatherMap gives one free, and you'll build a beautiful terminal
# weather card that updates based on whatever city you choose.
#
# 🎯 YOUR MISSION:
# 1) Comment: get your free API key at openweathermap.org/api
# 2) API_KEY = "your_key_here"  ← replace this
# 3) Fetch: https://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}&units=metric
# 4) Parse: temp, feels_like, humidity, wind_speed, description
# 5) Choose a weather emoji based on description (rain→🌧️, clear→☀️, etc.)
# 6) Print a formatted weather card in the terminal
#
# 💡 HINT: Use os.environ.get("OWM_API_KEY") to read the key from an
#          environment variable — safer than hardcoding it in source code!
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
# 🔑 Get your free API key at: https://openweathermap.org/api
# Then either:
#   a) Replace "your_key_here" below, OR
#   b) export OWM_API_KEY="your_key_here"  (recommended)

import requests
import os

# Read key from environment variable, fall back to placeholder
API_KEY = os.environ.get("OWM_API_KEY", "your_key_here")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather_emoji(description: str) -> str:
    """Return an emoji that matches the weather description."""
    desc = description.lower()
    if "thunder" in desc:
        return "⛈️"
    elif "rain" in desc or "drizzle" in desc:
        return "🌧️"
    elif "snow" in desc:
        return "❄️"
    elif "fog" in desc or "mist" in desc or "haze" in desc:
        return "🌫️"
    elif "cloud" in desc:
        return "☁️"
    elif "clear" in desc:
        return "☀️"
    else:
        return "🌤️"

def fetch_weather(city: str) -> dict | None:
    """Fetch weather data for the given city. Returns parsed dict or None."""
    if API_KEY == "your_key_here":
        print("⚠️  No API key set! Get one free at openweathermap.org/api")
        print("   Then: export OWM_API_KEY='your_actual_key'")
        return None

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    try:
        r = requests.get(BASE_URL, params=params, timeout=5)
        if r.status_code == 401:
            print("❌ Invalid API key. Check your OWM_API_KEY.")
            return None
        if r.status_code == 404:
            print(f"❌ City '{city}' not found. Try a different spelling.")
            return None
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        print("❌ Network error — check your internet connection.")
        return None
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
        return None

def print_weather_card(data: dict):
    """Print a beautiful terminal weather card."""
    city_name    = data["name"]
    country      = data["sys"]["country"]
    temp         = data["main"]["temp"]
    feels_like   = data["main"]["feels_like"]
    humidity     = data["main"]["humidity"]
    wind_speed   = data["wind"]["speed"]
    description  = data["weather"][0]["description"].capitalize()
    emoji        = get_weather_emoji(description)

    print("\n┌─────────────────────────────────────┐")
    print(f"│  {emoji}  WEATHER: {city_name}, {country:<20} │")
    print("├─────────────────────────────────────┤")
    print(f"│  🌡️  Temperature : {temp:>5.1f}°C             │")
    print(f"│  🤔 Feels like  : {feels_like:>5.1f}°C             │")
    print(f"│  💧 Humidity    : {humidity:>5}%              │")
    print(f"│  💨 Wind speed  : {wind_speed:>5.1f} m/s           │")
    print(f"│  📋 Conditions  : {description:<21} │")
    print("└─────────────────────────────────────┘")

# --- Main ---
print("🌍 THE WEATHER ORACLE")
city = input("Enter city name (e.g. London, Tokyo, New York): ").strip()
if not city:
    city = "London"

data = fetch_weather(city)
if data:
    print_weather_card(data)
else:
    # Demo mode — show the card with fake data so you can see the format
    print("\n📋 Demo mode (no API key — showing sample output):")
    demo = {
        "name": city or "London", "sys": {"country": "GB"},
        "main": {"temp": 18.5, "feels_like": 16.2, "humidity": 72},
        "wind": {"speed": 4.1},
        "weather": [{"description": "partly cloudy"}],
    }
    print_weather_card(demo)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ API keys — reading from environment variables with os.environ.get()
# ✅ params= in requests.get() — cleaner than manually building query strings
# ✅ Specific HTTP error codes — 401 (unauthorized), 404 (not found)
# ✅ Nested JSON parsing — data["main"]["temp"], data["weather"][0]["description"]
#
# 🔗 BUILDS ON: Exercise 181–182 (requests, JSON parsing, error handling)
# 🚀 NEXT: Exercise 184 — The Crypto Watcher

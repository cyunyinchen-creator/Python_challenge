import requests
def get_weather(city, lat, lon):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true")
    data = response.json()
    temperature = data['current_weather']['temperature']
    if temperature > 30:
        label = "🔥 Hot"
    elif temperature < 20:
        label = "🧥 Cool"
    else:
        label = "😊 Comfortable"
    print(f"{city}:{temperature}°C{label}")
get_weather("Taipei", 25.05, 121.53)
get_weather("Tokyo", 35.68, 139.69)
get_weather("Singapore", 1.35, 103.82)
get_weather("Hong Kong",22.31, 114.16)
get_weather("Shanghai", 31.23, 121.47)

import requests
def get_weather(city, lat, lon):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true")
    data = response.json()
    print(city, "temperature:", data['current_weather']['temperature'], "°C")

get_weather("Taipei", 25.05, 121.53)
get_weather("Tokyo", 35.68, 139.69)
get_weather("Singapore", 1.35, 103.82)


    
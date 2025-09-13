import requests

API_KEY = "b5b546946f68090c52a1482a928743ba"
CITY = "Chandigarh"

def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()
    temp = data["main"]["temp"]
    condition = data["weather"][0]["description"]
    return f"{CITY}: {temp}°C, {condition}"

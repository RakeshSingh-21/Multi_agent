import requests

API_KEY = "YOUR_API_KEY"

def weather_agent(query):
    if "weather" in query.lower() or "temperature" in query.lower():
        city = "mumbai"

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        res = requests.get(url).json()

        if "main" in res:
            return f"Temperature in {city}: {res['main']['temp']}°C"
        else:
            return "Weather not found"

    return None
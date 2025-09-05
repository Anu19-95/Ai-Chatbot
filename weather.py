import requests

def get_weather(city):
    # Uses wttr.in free weather API
    url = f"https://wttr.in/{city}?format=3"
    try:
        resp = requests.get(url)
        return resp.text if resp.ok else "Weather service not available."
    except Exception as e:
        return f"Error fetching weather: {e}"
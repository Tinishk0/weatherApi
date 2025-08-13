from fastapi import FastAPI, Query
import requests

app = FastAPI()

API_KEY = "9b0d00e4cfbcee02e791b6621d9636b9"
url = "https://api.openweathermap.org/data/2.5/weather"

@app.get("/")
def read_root():
    return {"message": "Hello! This is my first API with FastAPI"}

@app.get("/weather")
def get_weather(city: str = Query(..., description="Name of the city")):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    response = requests.get(url, params=params)

   
    print("RESPONSE JSON:", response.json())

    
    if response.status_code != 200:
        return {
            "error": "City not found or API error.",
            "details": response.json()
        }

    data = response.json()

    return {
        "city": data.get("name", "N/A"),
        "temperature": data.get("main", {}).get("temp", "N/A"),
        "weather": data.get("weather", [{}])[0].get("description", "N/A"),
        "humidity": data.get("main", {}).get("humidity", "N/A"),
        "wind_speed": data.get("wind", {}).get("speed", "N/A")
    }

import requests

data = requests.get("https://api.open-meteo.com/v1/forecast", params={
    "latitude": 43.04,     # Milwaukee
    "longitude": -87.91,
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,snowfall_sum",
    "timezone": "America/Chicago",
    "temperature_unit": "fahrenheit",
    "precipitation_unit": "inch",
    "forecast_days": 5,
}, timeout=10).json()

day = data["daily"]

for i in range(5):
    print("Date:", day["time"][i])
    print("  High:", day["temperature_2m_max"][i], "F")
    print("  Low:", day["temperature_2m_min"][i], "F")
    print("  Chance of rain or snow:", day["precipitation_probability_max"][i], "%")
    print("  Snowfall:", day["snowfall_sum"][i], "inches")
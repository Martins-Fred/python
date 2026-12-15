import requests

response = requests.get(
    "https://wttr.in/London?format=j1",
    timeout=10
)

data = response.json()

current = data["current_condition"][0]
location = data["nearest_area"][0]["areaName"][0]["value"]

print(f"Location: {location}")
print(f"Temperature: {current['temp_C']} C")
print(f"Feels like: {current['FeelsLikeC']} C")
print(f"Condition: {current['weatherDesc'][0]['value']}")
print(f"Humidity: {current['humidity']}%")
print(f"Wind: {current['windspeedKmph']} km/h")

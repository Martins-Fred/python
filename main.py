import requests

response = requests.get(
    "https://wttr.in/London?format=j1",
    timeout=10
)

data = response.json()

print(data)

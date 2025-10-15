import requests

print('burak')
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 41.085565,
    "longitude": 29.032244,
    "hourly": "temperature_2m"
}

response = requests.get(url, params=params)
if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print("API request failed with status code:", response.status_code)
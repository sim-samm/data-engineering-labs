#Imports
import requests
import os

# Variables
key = os.getenv("WEATHER_KEY")
city_name = "Portland"
state = "or"
country_code = "840" #USA
limit = 5

print("Is it Raining in Portland???\n")

# Build Geo URL
geo_url = (
    "http://api.openweathermap.org/geo/1.0/direct?"
    f"q={city_name},{state},{country_code}"
    f"&limit={limit}"
    f"&appid={key}"
)

# Make Request for City's Goe-location
geo_response = requests.get(geo_url)

if geo_response.ok:
    geo_data = geo_response.json()
else:
    print(f"Request Failed: {geo_response.status_code}: {geo_response.reason}")

# Get Latitude and Longitude
latitude = None
longitude = None
for city in geo_data:
    if city['name'] == city_name and city['state'] == 'Oregon' and city['country'] == 'US':
        latitude = city['lat']
        longitude = city['lon']

# Weather URL
weather_url = (
    "http://api.openweathermap.org/data/2.5/weather?"
    f"lat={latitude}"
    f"&lon={longitude}"
    f"&appid={key}"
)

# Request Weather Data
weather_response = requests.get(weather_url)

if weather_response.ok:
    weather_data = weather_response.json()
else:
    print(f"Request Failed: {weather_response.status_code}: {weather_response.reason}")

if weather_data['weather'][0]['main'] == 'Rain':
    print("☔ Alert: It's raining in Portland. Shocking, we know.\n")
else:
    print("🌤️ Miracle in progress: It's *not* raining in Portland. Tell the news.\n")

# Forecast URL
forecast_url = (
    "http://api.openweathermap.org/data/2.5/forecast?"
    f"lat={latitude}"
    f"&lon={longitude}"
    "&cnt=24"
    f"&appid={key}"
)

forecast_response = requests.get(forecast_url)

if forecast_response.ok:
    forecast_data = forecast_response.json()
else:
    print(f"Request Failed: {forecast_response.status_code}: {forecast_response.reason}")

is_rainy = False
for forecast in forecast_data['list']:
    weather = forecast['weather'][0]
    if weather['main'] == 'Rain':
        is_rainy = True
        break  # Like a cheap umbrella in a windstorm

print("🌦️ 3-Day Forecast 🌦️")
if is_rainy:
    print("☔ Rain is coming. Cancel your picnic, summon your ducks.\n")
else:
    print("🌞 No rain! Go frolic responsibly.\n")
import config
import requests
import time

def get_weather_forecast(lat, lon):
    weatherUrl = f"{config.BASE_URL_WEATHER}/forecast?lat={lat}&lon={lon}&units=metric&appid={config.API_KEY}"
    try:
        weatherResponse = requests.get(weatherUrl, timeout=config.TIMEOUT_SECONDS)
        weatherResponse.raise_for_status() 
        weatherData = weatherResponse.json()
        return weatherData
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        return None
    except requests.exceptions.ConnectionError:
        print("Connection error occurred. Please check your network connection.")
        return None
    except requests.exceptions.Timeout:
        print("The request timed out. Please try again later.")
        return None

def get_longitude_latitude(cityName, limit=1):
    geoapiUrl = f"{config.BASE_URL_GEOAPI}/direct?q={cityName}&limit={limit}&appid={config.API_KEY}"
    try:
        geoapiResponse = requests.get(geoapiUrl, timeout=config.TIMEOUT_SECONDS)
        geoapiResponse.raise_for_status() 
        geoapiData = geoapiResponse.json()
        if not geoapiData:
            print("No data found for the specified city.")
            return None, None
        lat = geoapiData[0]["lat"]
        lon = geoapiData[0]["lon"]
        return lat, lon
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        return None, None
    except requests.exceptions.ConnectionError:
        print("Connection error occurred. Please check your network connection.")
        return None, None

lat, lon = get_longitude_latitude("Jakarta")
if lat is not None and lon is not None:
    weatherData = get_weather_forecast(lat, lon)
    if weatherData is not None:
        now_timestamp = int(time.time())
    
        closest_forecast_for_each_day = {}
        smallest_difference = float('inf') 
        for forecast in weatherData['list']:
            forecast_time = forecast['dt']
            forecast_date = time.strftime('%Y-%m-%d', time.localtime(forecast_time))
            difference = abs(forecast_time - now_timestamp)
            
            if (forecast_date not in closest_forecast_for_each_day) or (difference < smallest_difference):
                closest_forecast_for_each_day[forecast_date] = forecast
                smallest_difference = difference
        for date, forecast in closest_forecast_for_each_day.items():
            temp = forecast['main']['temp']
            formattedDate = time.strftime('%a, %d %b %Y', time.localtime(forecast['dt']))
            print(f"{formattedDate}: {temp}°C")
    else:
        print("Failed to retrieve weather data.")

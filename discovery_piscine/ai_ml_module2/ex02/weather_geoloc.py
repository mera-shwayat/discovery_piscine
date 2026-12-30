#!/usr/bin/env python3
import openmeteo_requests
import requests


def main():
    while True:
        location = input("Location?: ").strip()
        if not location:
            print("Location cannot be empty")
        else:
            break

    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {"name": location, "count": 1}

    try:
        answer = requests.get(geo_url, params=geo_params, timeout=10)
        answer.raise_for_status()
        data = answer.json()
    except Exception:
        print("Error: could not search for the location. Check your internet connection and try again.")
        return

    if not data.get("results"):
        print(f"Location not found: {location}")
        return

    city = data["results"][0]
    latitude = city["latitude"]
    longitude = city["longitude"]
    name = city["name"]

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "relative_humidity_2m", "cloud_cover", "wind_speed_10m"],
    }

    try:
        openmeteo = openmeteo_requests.Client()
        responses = openmeteo.weather_api(url, params=params)
        response = responses[0]
        current = response.Current()
        temperature = round(current.Variables(0).Value())
        humidity = round(current.Variables(1).Value())
        cloud = round(current.Variables(2).Value())
        wind = round(current.Variables(3).Value())
    except Exception:
        print("Error: could not get the weather. Check your internet connection and try again.")
        return

    print(f"The current weather in {name} is:")
    print(f"- temperature(C): {temperature}")
    print(f"- humidity: {humidity}%")
    print(f"- cloud: {cloud}%")
    print(f"- wind: {wind}km/h")


try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\nGoodbye!")
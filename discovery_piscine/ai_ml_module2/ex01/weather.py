#!/usr/bin/env python3
import openmeteo_requests


def main():
    while True:
        try:
            Latitude = float(input("Latitude?: "))
        except ValueError:
            print("Latitude must be a number")
        else:
            if not -90 <= Latitude <= 90:
                print("Latitude must be between -90 and 90")
            else:
                break

    while True:
        try:
            Longitude = float(input("Longitude?: "))
        except ValueError:
            print("Longitude must be a number")
        else:
            if not -180 <= Longitude <= 180:
                print("Longitude must be between -180 and 180")
            else:
                break

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": Latitude,
        "longitude": Longitude,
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

    print("The current weather for this location is:")
    print(f"- temperature(C): {temperature}")
    print(f"- humidity: {humidity}%")
    print(f"- cloud: {cloud}%")
    print(f"- wind: {wind}km/h")


try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\nGoodbye!")
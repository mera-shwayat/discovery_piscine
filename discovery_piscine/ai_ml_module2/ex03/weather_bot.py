#!/usr/bin/env python3
import openmeteo_requests
import requests

# If the question has one of these words, it is about the weather
WEATHER_WORDS = {
    "weather", "temperature", "humidity", "humid", "cloud", "clouds", "cloudy",
    "wind", "windy", "sky", "hot", "cold", "warm", "sunny", "rain", "raining",
    "rainy", "snow", "snowing", "forecast", "degrees",
}

# Words that can come just before a place name
PLACE_WORDS = {"in", "at", "for", "of", "near"}

# Common words that are never part of the place name
OTHER_WORDS = {
    "a", "an", "the", "is", "are", "it", "be", "will", "do", "does", "can",
    "could", "would", "you", "i", "me", "my", "we", "tell", "give", "show",
    "say", "know", "want", "like", "what", "what's", "whats", "how", "how's",
    "hows", "and", "or", "with", "about", "there", "please", "hi", "hello",
    "hey", "current", "currently", "now", "right", "today", "tonight",
    "tomorrow", "morning", "evening", "night", "moment", "outside", "city",
}

STOP_WORDS = WEATHER_WORDS | PLACE_WORDS | OTHER_WORDS


def split_words(question):
    # Put spaces around , ? ! ; so they become separate words
    for sign in ",?!;":
        question = question.replace(sign, f" {sign} ")
    # Remove the dot at the end of a sentence, and use only one kind of '
    return question.replace("’", "'").strip().rstrip(".").split()


def is_weather_question(words):
    return any(word.lower() in WEATHER_WORDS for word in words)


def find_location(words):
    # 1) Look for a place after "in", "for"... starting from the end
    for i in range(len(words) - 1, -1, -1):
        if words[i].lower() in PLACE_WORDS:
            place = []
            for word in words[i + 1:]:
                if word.lower() == "the" and not place:
                    continue
                if word.lower() in STOP_WORDS or word in ",?!;":
                    break
                place.append(word)
            if place:
                return " ".join(place)

    # 2) No "in": keep the words we do not know (example: "Paris weather")
    place = [w for w in words if w.lower() not in STOP_WORDS and w not in ",?!;"]
    return " ".join(place)


def get_city(location):
    # Same as ex02: turn the place name into latitude and longitude
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {"name": location, "count": 1}
    answer = requests.get(geo_url, params=geo_params, timeout=10)
    answer.raise_for_status()
    results = answer.json().get("results")
    if not results:
        return None
    return results[0]


def get_weather(latitude, longitude):
    # Same as ex01: ask for the current weather
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "relative_humidity_2m", "cloud_cover", "wind_speed_10m"],
    }
    openmeteo = openmeteo_requests.Client()
    responses = openmeteo.weather_api(url, params=params)
    current = responses[0].Current()
    # Variables have the same order as the "current" list above
    return [round(current.Variables(i).Value()) for i in range(4)]


def describe_clouds(cloud):
    # Turn the percentage into words
    if cloud < 10:
        return "there are no clouds in the sky"
    if cloud < 50:
        return "there are a few clouds in the sky"
    return "there are a lot of clouds in the sky"


def answer_question(question):
    words = split_words(question)

    if not is_weather_question(words):
        return "Sorry, I can only answer questions about the weather."

    location = find_location(words)
    if not location:
        return "Please add a place to your question, like: What is the weather in Paris?"

    try:
        city = get_city(location)
        if city is None:
            return f"Sorry, I could not find this place: {location}"
        temperature, humidity, cloud, wind = get_weather(city["latitude"], city["longitude"])
    except Exception:
        return "Error: could not get the weather. Check your internet connection and try again."

    return (
        f"The current weather in {city['name']} is a temperature of {temperature} degrees (C), "
        f"a humidity of {humidity}%, {describe_clouds(cloud)} and a wind of {wind}km/h."
    )


def main():
    print("Ask me about the current weather in any place (type 'exit' to quit).")
    while True:
        question = input("Ask?: ").strip()
        if not question:
            continue
        if question.lower() in ("exit", "quit", "bye"):
            print("Goodbye!")
            break
        print(answer_question(question))


try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\nGoodbye!")
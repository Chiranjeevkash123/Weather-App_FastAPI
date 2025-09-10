# File: api_tester.py

import requests
import json # Import the json library to pretty-print the output

# --- Configuration ---
# !!! IMPORTANT: Replace with your actual API key !!!
API_KEY = "e608a66c054c61725db788e558cb56f3"

# --- City to check ---
# Change this to any city you want to test
CITY_NAME = "Paris"
# ---

def get_all_weather_data(api_key, city):
    """
    Fetches and displays all raw weather data for a given city from OpenWeatherMap.
    """
    # 1. Construct the API URL
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    print(f"▶️  Requesting data for: {city}")
    print(f"🔗 URL: {url}\n")

    try:
        # 2. Make the API request
        response = requests.get(url)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status() 

        # 3. Parse the JSON response into a Python dictionary
        data = response.json()

        # 4. Pretty-print the entire dictionary
        print("✅ Success! Full API Response:")
        # Use json.dumps to format the output with an indent of 4 spaces for readability
        print(json.dumps(data, indent=4))

    except requests.exceptions.HTTPError as http_err:
        # Handle specific HTTP errors, like 401 (Unauthorized) or 404 (Not Found)
        print(f"❌ HTTP Error occurred: {http_err}")
        print(f"   Check if your API key is correct and the city name is valid.")
    except Exception as err:
        # Handle other errors (like network issues)
        print(f"❌ An other error occurred: {err}")

# --- Run the function ---
if __name__ == "__main__":
    get_all_weather_data(API_KEY, CITY_NAME)
import os

# Get the API key from an environment variable
API_KEY = os.getenv("API_KEY")

# Import necessary libraries
import requests
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

# Create an instance of the FastAPI application
app = FastAPI()

# Set up the Jinja2 templating engine to find HTML files in the "templates" directory
templates = Jinja2Templates(directory="templates")

# !!! IMPORTANT !!!
# Replace "YOUR_API_KEY_HERE" with your actual API key from OpenWeatherMap
API_KEY = os.getenv("API_KEY")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """
    This function handles GET requests to the main URL ("/").
    It renders the initial HTML page with the search form.
    """
    # The "request" context is required by Jinja2
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/", response_class=HTMLResponse)
async def get_weather(request: Request, city: str = Form(...)):
    """
    This function handles POST requests when the user submits the form.
    It fetches weather data and re-renders the page with that data.
    """
    # Print the city name entered by the user to the terminal
    print(f"✅ Received city input: {city}")

    # Construct the URL for the OpenWeatherMap API call
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    # Make the API call using the requests library
    response = requests.get(url)

    # Parse the JSON response from the API
    weather_data = response.json()

    # Print the full raw JSON response to the terminal for debugging
    print("🔍 Full API Response:")
    print(weather_data)
    
    weather_info = None
    # Check if the API call was successful (status code 200)
    if weather_data.get("cod") == 200:
        # If successful, create a dictionary with the needed weather details
        weather_info = {
            "city": weather_data["name"],
            "country": weather_data["sys"]["country"],
            "temperature": weather_data["main"]["temp"],
            "humidity": weather_data["main"]["humidity"],
            "feels": weather_data["main"]["feels_like"],
            "temp_min": weather_data["main"]["temp_min"],
            "temp_max": weather_data["main"]["temp_max"],
            "description": weather_data["weather"][0]["description"].title() # Capitalize the description
            # You can add more fields here as needed
        }
    else:
        # If the API call fails (e.g., city not found), print an error
        print(f"❌ Error fetching weather for {city}: {weather_data.get('message', 'Unknown error')}")


    # Re-render the HTML page, passing the weather_info dictionary to the template.
    # If weather_info is None, the template will not display the weather section.
    return templates.TemplateResponse("index.html", {"request": request, "weather": weather_info})
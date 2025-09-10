# 🌤️ FastAPI Weather Forecast App

A simple and elegant web application built with FastAPI and Python that provides real-time weather forecasts for any city in the world. This project was built to demonstrate fundamental full-stack development principles, including backend API handling, frontend templating, and deployment.

---

## 🚀 Live Demo

You can view the live deployed version of this application here:

**(https://weather-app-fastapi-3c6x.onrender.com))**



---

## ✨ Features

* **Real-Time Weather Data:** Enter any city name to get the current weather conditions.
* **Detailed Forecast:** Displays temperature, "feels like" temperature, humidity, and a weather description.
* **Clean & Responsive UI:** A simple and user-friendly interface that works on both desktop and mobile devices.
* **Fast Backend:** Built with the high-performance **FastAPI** framework.

---

## 🛠️ Tech Stack

This project is built with the following technologies:

* **Backend:** Python, FastAPI
* **Frontend:** HTML, Jinja2
* **API:** OpenWeatherMap API
* **Server:** Uvicorn
* **Deployment:** Render

---

## ⚙️ Local Setup and Deployment Guide

This guide will walk you through setting up the project locally and deploying it to the web using Render.

### Step 1: Clone the Repository

First, clone this repository to your local machine.

```bash
git clone https://github.com/Chiranjeevkash123/Weather-App_FastAPI.git
cd fastapi-weather-app
```

### Step 2: Create and Activate a Virtual Environment

It's best practice to use a virtual environment to manage project dependencies.

```bash
# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

Create a `requirements.txt` file to list all the necessary Python libraries. This file is crucial for deployment.

```bash
Check the requirements.txt file and install all the libraries and modules
```

### Step 4: Secure Your API Key

You will need an API key from [OpenWeatherMap](https://openweathermap.org/appid). To keep your key secure, we will use an environment variable.

1.  **Modify `main.py`:**
    * Import the `os` library at the top: `import os`.
    * Replace the hardcoded API key line with: `API_KEY = os.getenv("API_KEY")`.

2.  **(For Local Testing Only)** Create a file named `.env` and add your API key to it like this:
    ```
    API_KEY=your_actual_api_key_here
    ```
    *To make this work locally, you'll need to install `python-dotenv` (`pip install python-dotenv`) and add code to `main.py` to load it.*

### Step 5: Prepare for Deployment

Create a `Procfile` to tell the hosting service how to run the app.

1.  Create a new file named `Procfile` (no extension) in your project root.
2.  Add this single line to the file:
    ```
    web: uvicorn main:app --host 0.0.0.0 --port $PORT
    ```

### Step 6: Push to GitHub

Upload your prepared code to a new GitHub repository.

```bash
git init
git add .
git commit -m "Initial commit of weather app"
git remote add origin [https://github.com/YOUR_USERNAME/fastapi-weather-app.git](https://github.com/YOUR_USERNAME/fastapi-weather-app.git)
git push -u origin main
```

### Step 7: Deploy on Render

1.  **Sign Up:** Go to [Render.com](https://render.com/) and create a free account, linking your GitHub.
2.  **New Web Service:** On the dashboard, click **New +** -> **Web Service** and select your GitHub repository.
3.  **Configure:**
    * **Name:** Give your app a unique name.
    * **Runtime:** Python 3.
    * **Build Command:** `pip install -r requirements.txt`.
    * **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`.
    * **Instance Type:** Select the **Free** tier.
4.  **Add Environment Variable:**
    * Go to the **Environment** tab.
    * Click **Add Environment Variable**.
    * **Key:** `API_KEY`
    * **Value:** Paste your actual OpenWeatherMap API key here.
5.  **Create Service:** Click **Create Web Service**. Render will deploy your app, and it will be live at the provided URL in a few minutes.

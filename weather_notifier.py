import requests
from plyer import notification

# ===========================
# OpenWeatherMap API Details
# ===========================
API_KEY = "f4708bf1bdb4f1e40695d5c6bcfa2e87"   # <-- Yahan apni API Key paste karo
CITY = input("Enter City Name: ").strip()

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:

        data = response.json()

        weather = data["weather"][0]["main"]
        description = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        feels_like = data["main"]["feels_like"]
        pressure = data["main"]["pressure"]
        country = data["sys"]["country"]

        # ===========================
        # Smart Weather Advice
        # ===========================
        if weather == "Clear":
            advice = "☀️ It's a sunny day. Stay hydrated."

        elif weather == "Clouds":
            advice = "☁️ Cloudy weather. Have a great day!"

        elif weather == "Rain":
            advice = "🌧️ Don't forget to carry an umbrella."

        elif weather == "Thunderstorm":
            advice = "⛈️ Stay indoors and avoid open areas."

        elif weather == "Drizzle":
            advice = "🌦️ Light rain expected. Carry an umbrella."

        elif weather == "Mist":
            advice = "🌫️ Drive carefully due to low visibility."

        elif weather == "Snow":
            advice = "❄️ Wear warm clothes."

        else:
            advice = "🌍 Have a nice day!"

        # ===========================
        # Terminal Output
        # ===========================
        print("\n🌤 WEATHER REPORT")
        print("-" * 35)
        print(f"📍 City        : {CITY}")
        print(f"🌍 Country     : {country}")
        print(f"🌡️ Temperature : {temperature:.2f}°C")
        print(f"🥵 Feels Like  : {feels_like:.2f}°C")
        print(f"☁️ Weather     : {description.title()}")
        print(f"💧 Humidity    : {humidity}%")
        print(f"📊 Pressure    : {pressure} hPa")
        print(f"🌬️ Wind Speed  : {wind_speed:.2f} m/s")
        print(f"💡 Advice      : {advice}")
        print("-" * 35)

        # ===========================
        # Desktop Notification
        # ===========================
        notification.notify(
            title=f"🌤 Weather Update - {CITY}",
            message=f"""🌡️ Temperature: {temperature:.2f}°C
☁️ Weather: {description.title()}
💧 Humidity: {humidity}%
🌬️ Wind: {wind_speed:.2f} m/s

💡 {advice}""",
            app_name="Weather Notifier",
            timeout=10
        )

        print("\n✅ Notification Sent Successfully!")

    elif response.status_code == 401:
        print("❌ Invalid API Key!")
        print("Please check your OpenWeatherMap API key.")

    elif response.status_code == 404:
        print("❌ Invalid City Name!")
        print("Please enter a valid city.")

        notification.notify(
            title="Weather Notifier",
            message="Invalid city name. Please try again.",
            app_name="Weather Notifier",
            timeout=5
        )

    else:
        print(f"❌ Server Error: {response.status_code}")
        print(response.text)

except requests.exceptions.ConnectionError:
    print("❌ No Internet Connection.")

except requests.exceptions.Timeout:
    print("❌ Request Timed Out.")

except Exception as e:
    print("❌ Unexpected Error:", e)
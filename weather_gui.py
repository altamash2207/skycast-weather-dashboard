import tkinter as tk
import requests
from tkinter import messagebox

API_KEY = "f4708bf1bdb4f1e40695d5c6bcfa2e87"

# Create Main Window
root = tk.Tk()

# Window Title
root.title("Weather Dashboard Pro")

# Window Size
root.geometry("700x750")

# Prevent Resize
root.resizable(False, False)

# Background Color
root.configure(bg="#1E1E1E")

from datetime import datetime

# ==========================
# Header
# ==========================
header = tk.Label(
    root,
    text="🌤 Weather Dashboard Pro",
    font=("Segoe UI", 22, "bold"),
    bg="#1E1E1E",
    fg="white"
)
header.pack(pady=(20, 5))

# ==========================
# Date & Time
# ==========================
time_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 11),
    bg="#1E1E1E",
    fg="white"
)
time_label.pack()


def update_time():
    current = datetime.now().strftime("%d-%m-%Y | %I:%M:%S %p")
    time_label.config(text=current)
    root.after(1000, update_time)

update_time()

def get_weather():

    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning("Warning", "Please enter a city name.")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            messagebox.showerror("Error", "City not found!")
            return

        data = response.json()

        weather = data["weather"][0]["main"]
        description = data["weather"][0]["description"]

        temp = data["main"]["temp"]
        feels = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind = data["wind"]["speed"]
        country = data["sys"]["country"]

        city_label.config(text=city.title())
        country_label.config(text=country)

        temp_label.config(text=f"🌡 Temperature : {temp:.2f}°C")
        feels_label.config(text=f"🥵 Feels Like : {feels:.2f}°C")
        weather_label.config(text=f"☁ Weather : {description.title()}")
        humidity_label.config(text=f"💧 Humidity : {humidity}%")
        wind_label.config(text=f"🌬 Wind Speed : {wind:.2f} m/s")
        pressure_label.config(text=f"📊 Pressure : {pressure} hPa")

        if weather == "Clear":
            advice = "☀️ Stay hydrated and enjoy the sunshine."
            icon = "☀️"

        elif weather == "Clouds":
            advice = "☁️ Cloudy weather. Have a great day!"
            icon = "☁️"

        elif weather == "Rain":
            advice = "🌧️ Carry an umbrella."
            icon = "🌧️"

        elif weather == "Thunderstorm":
            advice = "⛈️ Stay indoors."
            icon = "⛈️"

        elif weather == "Snow":
            advice = "❄️ Wear warm clothes."
            icon = "❄️"

        elif weather == "Mist":
            advice = "🌫️ Drive carefully."
            icon = "🌫️"

        else:
            advice = "🌍 Have a nice day!"
            icon = "🌤"

        icon_label.config(text=icon)
        advice_label.config(text=advice)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ==========================
# Search Frame
# ==========================
search_frame = tk.Frame(root, bg="#1E1E1E")
search_frame.pack(pady=20)

city_entry = tk.Entry(
    search_frame,
    font=("Segoe UI", 14),
    width=25
)
city_entry.grid(row=0, column=0, padx=10)

search_btn = tk.Button(
    search_frame,
    text="🔍 Search",
    font=("Segoe UI", 12, "bold"),
    bg="#007ACC",
    fg="white",
    activebackground="#005A9E",
    activeforeground="white",
    bd=0,
    padx=12,
    pady=6,
    cursor="hand2",
    command=get_weather
)
search_btn.grid(row=0, column=1)

# ==========================
# Weather Card
# ==========================
card = tk.Frame(
    root,
    bg="#2D2D30",
    bd=0,
    highlightthickness=2,
    highlightbackground="#3E3E42"
)
card.pack(padx=20, pady=20, fill="both", expand=True)

icon_label = tk.Label(
    card,
    text="🌤",
    font=("Segoe UI Emoji", 40),
    bg="#2D2D30",
    fg="white"
)
icon_label.pack(pady=15)

city_label = tk.Label(
    card,
    text="City",
    font=("Segoe UI", 18, "bold"),
    bg="#2D2D30",
    fg="white"
)
city_label.pack()

country_label = tk.Label(
    card,
    text="Country",
    font=("Segoe UI", 12),
    bg="#2D2D30",
    fg="white"
)
country_label.pack(pady=(0, 10))

temp_label = tk.Label(
    card,
    text="🌡 Temperature : -- °C",
    font=("Segoe UI", 13),
    bg="#2D2D30",
    fg="white"
)
temp_label.pack()

feels_label = tk.Label(
    card,
    text="🥵 Feels Like : -- °C",
    font=("Segoe UI", 13),
    bg="#2D2D30",
    fg="white"
)
feels_label.pack()

weather_label = tk.Label(
    card,
    text="☁ Weather : --",
    font=("Segoe UI", 13),
    bg="#2D2D30",
    fg="white"
)
weather_label.pack()

humidity_label = tk.Label(
    card,
    text="💧 Humidity : -- %",
    font=("Segoe UI", 13),
    bg="#2D2D30",
    fg="white"
)
humidity_label.pack()

wind_label = tk.Label(
    card,
    text="🌬 Wind Speed : -- m/s",
    font=("Segoe UI", 13),
    bg="#2D2D30",
    fg="white"
)
wind_label.pack()

pressure_label = tk.Label(
    card,
    text="📊 Pressure : -- hPa",
    font=("Segoe UI", 13),
    bg="#2D2D30",
    fg="white"
)
pressure_label.pack()

advice_label = tk.Label(
    card,
    text="💡 Weather advice will appear here.",
    font=("Segoe UI", 12, "bold"),
    bg="#2D2D30",
    fg="#00FF7F",
    wraplength=500,
    justify="center"
)
advice_label.pack(pady=15)

# Run Window
root.mainloop()
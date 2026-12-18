# prolog
# Name: Daniel Schlais
# Purpose: 
# A weather application that shows a 5-day forecast for the entered (city, state).
# Uses Open-Meteo's free Geocoding and Forecast APIs.
# All used PNG icons are from Dovora Interactives 2026 Free Weather Icon Pack.
# Pre-conditions: 
# The user must enter a valid (city, state).
# Requires graphics.py and requests library.
# Weather PNG icons must be in the same directory as this program.
# Post-conditions:
# The program will display a 5-day forecast for the entered (city, state).

from graphics import *
from datetime import date
import requests

# Researched hex codes and found ones that contrasted nice with eachother.
BACKGROUND_COLOR = "#2b2b2b"
TEXT_COLOR = "#F5F3EE"
BUTTON_COLOR = "#4a4a4a"

# A dictionary of US states and their abbreviations so the user can enter for example KY or Kentucky and it will work.
STATES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii",
    "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky",
    "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire",
    "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
    "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
    "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington",
    "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"
}
# Checks for a mouse click on the buttons.
def between(p1, p2, p3):
    return ((p1.getX() <= p2.getX() <= p3.getX()) and
           (p1.getY() <= p2.getY() <= p3.getY()))

# Helper function so the font color and size doesn't have to be repeated later.
def make_text(win, x, y, words, size):
    label = Text(Point(x, y), words)
    label.setSize(size)
    label.setTextColor(TEXT_COLOR)
    label.draw(win)
    return label

# Used to draw and center the text in the buttons when they are called later in the main.
def draw_button(win, p1, p2, label):
    box = Rectangle(p1, p2)
    box.setFill(BUTTON_COLOR)
    box.setOutline(TEXT_COLOR)
    box.draw(win)
    center = box.getCenter()
    make_text(win, center.getX(), center.getY(), label, 14)

#  Called by look_up() to turn the user's entered city and state into coordiantes using the API.
def find_location(city, state):
    if state.upper() in STATES:
        state = STATES[state.upper()]

    url = "https://geocoding-api.open-meteo.com/v1/search"
    settings = {"name": city, "count": 100, "countryCode": "US"}
    data = requests.get(url, params=settings, timeout=10).json()

# Loops through the API results and returns the matching city/state.
    if "results" in data:
        for place in data["results"]:
            if place.get("admin1", ""). lower() == state.lower():
                return place

    return None

# Called by look_up() after find_location() succeeds and uses the coordinates to grab the 5-day forecast data.
def get_forecast(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    settings = {
        "latitude": latitude,
        "longitude": longitude,
        "daily":
"weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "temperature_unit": "fahrenheit",
        "timezone": "auto",
        "forecast_days": 6 # show_forecast() skips the current day and shows the next 5.
    }
    data = requests.get(url, params=settings, timeout=10).json()
    return data["daily"]

# Called by show_forecast() to turn the API's weather code numbers into words.
def describe(code):
    if code == 0:
        return "Sunny"
    elif code <= 2:
        return "Partly Cloudy"
    elif code == 3:
        return "Cloudy"
    elif code <= 48:
        return "Foggy"
    elif code <= 57:
        return "Light Rain"
    elif code <= 67:
        return "Rain"
    elif code <= 77:
        return "Snow"
    elif code <= 82:
        return "Rain Showers"
    elif code <= 86:
        return "Snow Showers"
    else:
        return "Thunderstorms"

# Matches the sky description to the PNG image files in the directory folder.
def draw_icon(win, center, sky):
    filename = sky.lower().replace(" ", "_") + ".png"

    try:
        icon = Image(center, filename)
        icon.draw(win)
    except:
        icon = Rectangle(Point(center.getX() - 32, center.getY() - 32), Point(center.getX() + 32, center.getY() + 32))
        icon.setOutline("gray")
        icon.draw(win)

    return icon

# Called in main() when "Get Forecast" is clicked and loops through the 5 days, draws each row, then puts them in a list so they can be cleared later.
def show_forecast(win, daily):
    items = []

    for i in range (1, 6):
        row_y = 315 + (i - 1) * 70

        day = date.fromisoformat(daily["time"][i]).strftime("%a %b %d")
        sky = describe(daily["weather_code"][i])
        high = round(daily["temperature_2m_max"][i])
        low = round(daily["temperature_2m_min"][i])
        rain = f"{daily['precipitation_probability_max'][i]}%"

        items.append(draw_icon(win, Point(70, row_y), sky))
        items.append(make_text(win, 170, row_y, day, 16))
        items.append(make_text(win, 305, row_y, sky, 16))
        items.append(make_text(win, 460, row_y, f"{high}° / {low}°", 16))
        items.append(make_text(win, 570, row_y, rain, 16))

    return items

# Called in main() whenever the user clicks "Reset" to clear the current forecast.
def clear_items(items):
    for item in items:
        item.undraw()

# When "Get Forecast" is clicked it splits the user's input and connects find_location() and get_forecast() together.
def look_up(location):
    parts = location.split(",")

    if len(parts) != 2:
        return None, None, "Please type it as: City, State"

    city = parts[0].strip()
    state = parts[1].strip()

    try:
        place = find_location(city, state)
        if place == None:
            return None, None, f"Error: Could not find {city}, {state}"
        daily = get_forecast(place["latitude"], place["longitude"])
        return place, daily, ""
    except (requests.RequestException, KeyError):
        return None, None, "Error: Could not retrieve weather data"

# Sets up the program window, draws the entry box, buttons, and headers using all the previously set helper functions.
def main():
    win = GraphWin("Weather Forecast", 650, 660)
    win.setBackground(BACKGROUND_COLOR)

    title = make_text(win, 325, 35, "Weather Forecast", 26)
    title.setStyle("bold")
    make_text(win, 325, 80, "Enter: City, State (Example: Lexington, KY)", 14)

    entry = Entry(Point(325, 112), 35)
    entry.setFill(TEXT_COLOR)
    entry.setTextColor(BACKGROUND_COLOR)
    entry.setSize(14)
    entry.draw(win)

    draw_button(win, Point(70, 140), Point(220, 180), "Get Forecast")
    draw_button(win, Point(250, 140), Point(400, 180), "Reset")
    draw_button(win, Point(430, 140), Point(580, 180), "Quit")

    message = make_text(win, 325, 218, "", 18)
    message.setStyle("bold")

    make_text(win, 170, 255, "Day", 13)
    make_text(win, 305, 255, "Sky", 13)
    make_text(win, 460, 255, "High / Low", 13)
    make_text(win, 570, 255, "Rain %", 13)
    line = Line(Point(40, 275), Point(610, 275))
    line.setOutline("gray")
    line.draw(win)

    items = []
    running = True

# Keeps the window open and uses between() to check which button is clicked.
    while running:
        click = win.getMouse()

# If "Get Forecast" is clicked it clears the old forecast, requests the new one, and draws it.
        if between(Point(70, 140), click, Point(220, 180)):
            clear_items(items)
            items = []
            message.setText("Loading...")
            place, daily, error = look_up(entry.getText())

            if place == None:
                message.setText(error)
            else:
                message.setText(f"{place['name']}, {place['admin1']}")
                items = show_forecast(win, daily)

# If "Reset" is clicked it clears the forecast rows, text entry box, and status message.
        elif between(Point(250, 140), click, Point(400, 180)):
            clear_items(items)
            items = []
            entry.setText("")
            message.setText("")
# If "Quit" is clicked it stops the loop so win.close() can shut down the program.
        elif between(Point(430, 140), click, Point(580, 180)):
            running = False

    win.close()

main()

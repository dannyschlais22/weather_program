from graphics import *
from datetime import date
import requests

BACKGROUND_COLOR = "#2b2b2b"
TEXT_COLOR = "#F5F3EE"
BUTTON_COLOR = "4a4a4a"

WEATHER_ICONS = os.path.dirname(os.path.abspath(__file__))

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

def between(p1, p2, p3):
    return ((p1.getX() <= p2.getX() <= p3.getX()) and
           (p1.getY() <= p2.getY() <= p3.getY()))

def make_text(win, x, y, words, size):
    label = Text(Point(x, y), words)
    label.setSize(size)
    label.setTextColor(TEXT_COLOR)
    label.draw(win)
    return label

def draw_button(win, p1, p2, label):
    box = Rectangle(p1, p2)
    box.setFill("BUTTON_COLOR")
    box.setOutline("TEXT_COLOR")
    box.draw(win)
    center = box.getCenter()
    make_text(win, center.getX(), center.getY(), label, 14)

def find_location(city, state):
    if state.upper() in STATES:
        state = STATES[state.upper()]

    url = "https://geocoding-api.open-meteo.com/v1/search"
    settings = {"name": city, "count": 100, "countryCode": "US"}
    data = requests.get(url, params=settings, timeout=10).json()

    if "results" in data:
        for place in data["results"]:
            if place.get("admin1", ""). lower() == state.lower():
                return place

    return None

def get_forecast(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    settings = {
        "latitude": latitude,
        "longitude": longitude,
        "daily":
"weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "temperature_unit": "fahrenheit",
        "timezone": "auto",
        "forecast_days": 6
    }
    data = requests.get(url, params=settings, timeout=10).json()
    return data["daily"]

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

def build_report(place, daily):
    report = f"{place['name']}, {place['admin1']}\n\n"
    report += f"{'Day':<11}{'Sky':<15}{'High':>5}{'Low':>5}{'Rain':>6}\n"

    for i in range(1, 6):
        day = date.fromisoformat(daily["time"][i]).strftime("%a %b %d")
        sky = describe(daily["weather_code"][i])
        high = round(daily["temperature_2m_max"][i])
        low = round(daily["temperature_2m_min"][i])
        rain = f"{daily['precipitation_probability_max'][i]}%"
        report += f"{day:<11}{sky:<15}{high:>5}{low:>5}{rain:>6}\n"

    return report

def look_up(location):
    parts = location.split(",")

    if len(parts) != 2:
        return "Please type it as City, State"

    city = parts[0].strip()
    state= parts[1].strip()

    try:
        place = find_location(city, state)
        if place == None:
            return "Location not found"
        daily = get_forecast(place["latitude"], place["longitude"])
        return build_report(place, daily)
    except (requests.RequestException, KeyError):
        return "Error retrieving weather data, try again"

def main():
    win = GraphWin("Weather Program", 500, 450)
    win.setBackground(BACKGROUND_COLOR)

    title = Text(Point(250, 30), "Weather Forecast")
    title.setSize(20)
    title.setStyle("bold")
    title.draw(win)

    Text(Point(250, 70), "Enter: City, State (Example: Lexington, KY)").draw(win)
    entry = Entry(Point(250, 100), 30)
    entry.draw(win)

    draw_button(win, Point(60, 135), Point(200, 175), "Get Forecast")
    draw_button(win, Point(220, 135), Point(310, 175), "Reset")
    draw_button(win, Point(330, 135), Point(440, 175), "Quit")

    output = Text(Point(250, 300), "")
    output.setFace("courier")

    output.draw(win)

    running = True

    while running:
        
        click = win.getMouse()

        if between(Point(60, 135), click, Point(200, 175)):
            output.setText("Loading...")
            output.setText(look_up(entry.getText()))
        elif between(Point(220, 135), click, Point(310, 175)):
            entry.setText("")
            output.setText("")
        elif between(Point(330, 135), click, Point(440, 175)):
            running = False

    win.close()

main()

# Weather Forecast App

A desktop weather app written in Python. Enter a city and state and it shows the forecast for the next 5 days, with an icon for each day.

Built by Daniel Schlais for the Awesome INC internship FIO task (Web Development).

**Demo video:** https://drive.google.com/file/d/1U7mHoaPESaRBsFL2CW_Ay35ZIGKguzgJ/view?usp=sharing

## Task requirements

| Requirement | How the app does it |
| --- | --- |
| User can enter a location (city, state) | Type `City, State` in the entry box. Both `Lexington, KY` and `Lexington, Kentucky` work. |
| Displays the forecast for the next 5 days | Click **Get Forecast** to see the date, sky conditions, high / low temperature (°F), chance of rain and an icon for each of the next 5 days. |
| User can reset all data and start over | Click **Reset** to clear the forecast, the typed location and any message. |

If the location is typed in the wrong format, can't be found, or the connection fails, the app shows a message instead of crashing.

## How it works

The app uses two free endpoints from [Open-Meteo](https://open-meteo.com/en/docs):

1. **Geocoding API** turns the city and state into latitude and longitude.
2. **Forecast API** returns the daily weather for those coordinates.

The window, buttons and text are drawn with `graphics.py`. The program is split into small functions, each with one job (`find_location`, `get_forecast`, `describe`, `show_forecast`, `look_up` and so on).

## Design choices

- **Open-Meteo:** it's free, needs no sign-up or API key, and returns the daily highs, lows, weather codes and rain chances this task needed.
- **Desktop app and demo video:** I used `graphics.py` from my Python course, so I could build the full app with concepts I already know and spend my time learning how to use an API.
- **State abbreviations:** a dictionary converts `KY` to `Kentucky`, because the location search matches full state names. It also keeps cities with the same name, like Lexington, from mixing up states.

## Requirements

- Python 3.13 (written and tested on 3.13.7)
- The `requests` library
- `graphics.py` (included in this repo)

## Setup and run

1. Download or clone this repo and keep all the files in one folder.
2. Install requests:
   ```
   python3 -m pip install requests
   ```
3. Run the program from inside that folder:
   ```
   python3 weather_program.py
   ```

## Files

| File | What it is |
| --- | --- |
| `weather_program.py` | The program |
| `graphics.py` | John Zelle's graphics library |
| `*.png` | Weather icons (64x64), named after the weather: `sunny`, `partly_cloudy`, `cloudy`, `foggy`, `light_rain`, `rain`, `rain_showers`, `snow`, `snow_showers`, `thunderstorms` |

The program picks each icon by name, so the PNG files must be in the same folder as `weather_program.py`. If an icon is missing, it draws an empty box instead.

## Credits

- Weather data: [Open-Meteo](https://open-meteo.com/)
- Icons: Dovora Interactives 2026 Free Weather Icon Pack
- `graphics.py`: John Zelle

## About this project

The window, buttons, functions and loops come from my coursework. The new things I learned for this task were calling an API with `requests`, reading the data it sends back, and using `try`/`except` to handle errors. I used Claude to help fix small syntax errors and bugs in the code. 

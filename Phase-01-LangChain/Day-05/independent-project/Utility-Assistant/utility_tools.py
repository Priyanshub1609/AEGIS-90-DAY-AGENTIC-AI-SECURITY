import requests

from langchain.tools import tool


@tool
def calculate(a: float, b: float, operation: str) -> float:
    """Perform addition, subtraction, multiplication or division."""

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

    else:
        raise ValueError(
            "Invalid operation. Use add, subtract, multiply or divide."
        )

@tool
def convert_units(
    value: float,
    from_unit: str,
    to_unit: str
) -> float:
    """Convert between supported length, weight and temperature units."""

    from_unit = from_unit.lower().strip()
    to_unit = to_unit.lower().strip()

    # Kilometres to metres

    if from_unit == "km" and to_unit == "m":
        return value * 1000

    # Metres to kilmetres
    elif from_unit == "m" and to_unit == "km":
        return value/1000

    # Kilograms to grams
    elif from_unit =="kg" and to_unit == "g":
        return value * 1000

    # Grams to Kilograms
    elif from_unit == "g" and to_unit == "kg":
        return value / 1000

    # Celcius to Fahrenheit
    elif from_unit in ("c", "celcius") and to_unit in ("f", "fahrenheit"):
        return (value * 9 / 5) + 32

    # Fahrenheit to Celcius
    if from_unit in ("f", "fahrenheit") and to_unit in ("c", "celcius"):
        return (value - 32) * 5 / 9

    else:
        raise ValueError(
            f"Unsupported conversion: {from_unit} to {to_unit}"
        )



@tool
def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
) -> str:
    """
    Convert money between currencies using live exchange-rate data.
    Example: 100 USD to INR.
    """

    from_currency = from_currency.upper().strip()
    to_currency = to_currency.upper().strip()

    if amount < 0:
        return "Error: Amount cannot be negative."

    if len(from_currency) != 3 or len(to_currency) != 3:
        return "Error: Use valid three-letter currency codes."

    if from_currency == to_currency:
        return (
            f"{amount:.2f} {from_currency} = "
            f"{amount:.2f} {to_currency} (Rate: 1.0)"
        )

    url = (
        f"https://api.frankfurter.dev/v2/rate/"
        f"{from_currency}/{to_currency}"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        rate = float(data["rate"])
        rate_date = data["date"]

        converted_amount = amount * rate

        return (
            f"Currency Conversion Result:\n"
            f"Original Amount: {amount:.2f} {from_currency}\n"
            f"Converted Amount: {converted_amount:.2f} {to_currency}\n"
            f"Exchange Rate: 1 {from_currency} = "
            f"{rate:.6f} {to_currency}\n"
            f"Rate Date: {rate_date}"
        )

    except requests.exceptions.Timeout:
        return "Error: Currency API request timed out."

    except requests.exceptions.HTTPError:
        return (
            "Error: Currency API rejected the request. "
            "Check the currency codes."
        )

    except requests.exceptions.RequestException:
        return "Error: Unable to connect to the currency API."

    except (KeyError, ValueError, TypeError):
        return "Error: Invalid exchange-rate data received."



@tool
def get_weather(city: str) -> str:
    """
    Get current weather information for a city.
    Returns temperature, humidity, feels-like temperature,
    wind speed and weather conditions.
    """

    city = city.strip()

    if not city:
        return "Error: Please provide a city name."

    # Step 1: Find the city's geographical coordinates
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

    geocoding_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        geo_response = requests.get(
            geocoding_url,
            params=geocoding_params,
            timeout=10
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        results = geo_data.get("results", [])

        if not results:
            return f"Error: City '{city}' was not found."

        location = results[0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]
        country = location.get("country", "Unknown")

        # Step 2: Request weather data using coordinates
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "weather_code,"
                "wind_speed_10m"
            )
        }

        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        feels_like = current["apparent_temperature"]
        wind_speed = current["wind_speed_10m"]
        weather_code = current["weather_code"]
        observation_time = current["time"]

        # Step 3: Translate weather codes into descriptions
        weather_conditions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snowfall",
            73: "Moderate snowfall",
            75: "Heavy snowfall",
            80: "Rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            95: "Thunderstorm"
        }

        condition = weather_conditions.get(
            weather_code,
            "Unknown weather condition"
        )

        # Step 4: Return the final weather report
        return (
            f"Weather Report: {city_name}, {country}\n"
            f"Condition: {condition}\n"
            f"Temperature: {temperature} °C\n"
            f"Feels Like: {feels_like} °C\n"
            f"Humidity: {humidity}%\n"
            f"Wind Speed: {wind_speed} km/h\n"
            f"Observation Time: {observation_time}"
        )

    except requests.exceptions.Timeout:
        return "Error: Weather API request timed out."

    except requests.exceptions.HTTPError:
        return "Error: Weather API returned an HTTP error."

    except requests.exceptions.RequestException:
        return "Error: Unable to connect to the weather API."

    except (KeyError, ValueError, TypeError):
        return "Error: Invalid weather data received."

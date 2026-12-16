
import pytest

from utility_tools import (
    calculate,
    convert_units,
    convert_currency,
    get_weather
)


# CALCULATOR TESTS

def test_calculate_addition():
    result = calculate.invoke({
        "a": 20,
        "b": 10,
        "operation": "add"
    })
    assert result == 30


def test_calculate_multiplication():
    result = calculate.invoke({
        "a": 20,
        "b": 10,
        "operation": "multiply"
    })
    assert result == 200


def test_calculate_division_by_zero():
    with pytest.raises(ValueError):
        calculate.invoke({
            "a": 20,
            "b": 0,
            "operation": "divide"
        })


# UNIT CONVERTER TESTS

def test_kilometres_to_metres():
    result = convert_units.invoke({
        "value": 5,
        "from_unit": "km",
        "to_unit": "m"
    })
    assert result == 5000


def test_celsius_to_fahrenheit():
    result = convert_units.invoke({
        "value": 100,
        "from_unit": "c",
        "to_unit": "f"
    })
    assert result == 212


def test_unsupported_unit_conversion():
    with pytest.raises(ValueError):
        convert_units.invoke({
            "value": 10,
            "from_unit": "km",
            "to_unit": "kg"
        })


# CURRENCY CONVERTER TESTS

def test_currency_same_currency():
    result = convert_currency.invoke({
        "amount": 100,
        "from_currency": "INR",
        "to_currency": "INR"
    })
    assert "100.00 INR" in result


def test_currency_live_api():
    result = convert_currency.invoke({
        "amount": 100,
        "from_currency": "USD",
        "to_currency": "INR"
    })
    assert "Converted Amount:" in result
    assert "Exchange Rate:" in result
    assert "Rate Date:" in result


# WEATHER TOOL TESTS

def test_weather_live_api():
    result = get_weather.invoke({
        "city": "Delhi"
    })
    assert "Weather Report:" in result
    assert "Temperature:" in result
    assert "Humidity:" in result


def test_weather_empty_city():
    result = get_weather.invoke({
        "city": ""
    })
    assert "Error:" in result

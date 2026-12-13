import pytest
from config import validate_config


def test_valid_config():
    result = validate_config("AEGIS", "gemini-3.5-flash-lite", 30)
    assert result == True


def test_empty_app_name():
    with pytest.raises(ValueError):
        validate_config("", "gemini-3.5-flash-lite", 30)


def test_empty_model_name():
    with pytest.raises(ValueError):
        validate_config("AEGIS", "", 30)


def test_invalid_timeout():
    with pytest.raises(ValueError):
        validate_config("AEGIS", "gemini-3.5-flash-lite", -5)

def test_whitespace_app_name():
    with pytest.raises(ValueError):
        validate_config("   ", "gemini-3.5-flash-lite", 30)


def test_whitespace_model_name():
    with pytest.raises(ValueError):
        validate_config("AEGIS", "   ", 30)


def test_timeout_must_be_integer():
    with pytest.raises(ValueError):
        validate_config("AEGIS", "gemini-3.5-flash-lite", "30")
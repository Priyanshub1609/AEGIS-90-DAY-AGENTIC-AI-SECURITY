import sys
from pathlib import Path

import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from calculator_tools import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,divide_numbers
)

def test_addition():
    assert add_numbers.invoke({"a": 25, "b": 15}) == 40

def test_subtraction():
    assert subtract_numbers.invoke({"a":50, "b": 20}) == 30

def test_multiplication():
    assert multiply_numbers.invoke({"a": 12, "b":8}) == 96

def test_division():
    assert divide_numbers.invoke({"a": 100, "b": 4}) == 25

def test_division_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide_numbers.invoke({"a":100,"b":0})
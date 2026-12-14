import pytest

from expense_categorizer import (
    add_expense,
    calculate_total,
    calculate_average,
    calculate_category_totals
)

def test_add_expense():
    expenses = []
    add_expense(expenses,"Lunch",250,"Food")
    assert len(expenses) == 1

def test_invalid_amount():
    with pytest.raises(ValueError):
        add_expense([],"Lunch",-100,"Food")

def test_invalid_category():
    with pytest.raises(ValueError):
        add_expense([],"Game",300,"Games")


def test_calculate_total():
    expenses = [
        {"description": "Lunch", "amount": 250, "category": "Food"},
        {"description": "Metro", "amount": 100, "category": "Travel"}
    ]
    assert calculate_total(expenses) == 350


def test_calculate_average():
    expenses = [
        {"description": "Lunch", "amount": 250, "category": "Food"},
        {"description": "Metro", "amount": 100, "category": "Travel"}
    ]
    assert calculate_average(expenses) == 175


def test_empty_average():
    assert calculate_average([]) == 0

def test_empty_description():
    with pytest.raises(ValueError):
        add_expense([], "", 200, "Food")

def test_category_totals():
    expenses = [
        {"description": "Lunch", "amount": 250, "category": "Food"},
        {"description": "Dinner", "amount": 200, "category": "Food"},
        {"description": "Metro", "amount": 100, "category": "Travel"}
    ]

    result = calculate_category_totals(expenses)

    assert result == {"Food": 450, "Travel": 100}

def test_empty_total():
    assert calculate_total([]) == 0
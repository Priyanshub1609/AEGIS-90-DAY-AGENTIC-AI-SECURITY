import pytest
from task_tools import (
    create_task_plan,
    calculate_task_cost,
    delete_file
)

def test_create_task_plan():
    result = create_task_plan.invoke({
        "task": "Launch an online store"
    })

    assert "Launch an online store" in result
    assert "Suggest execution plan" in result

def test_empty_task():
    result = create_task_plan.invoke({
        "task": ""
    })

    assert "Error" in result

def test_calculate_task_cost():
    result = calculate_task_cost.invoke({
        "quantity":25,
        "cost_per_item":120
    })

    assert result == 3000

def test_negative_cost():
    try:
        calculate_task_cost.invoke({
            "quantity": -5,
            "cost_per_item": 100
        })
        assert False, "Expected ValueError"
    except ValueError:
        assert True

def test_delete_file_is_demo_only():
    result = delete_file.invoke({
        "filename": "demo.txt"

    })

    assert "DEMO" in result

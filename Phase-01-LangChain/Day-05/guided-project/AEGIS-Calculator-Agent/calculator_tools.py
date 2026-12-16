from langchain.tools import tool

@tool
def add_numbers(a:float, b:float) -> float:
    """Add two numbers and return their sum"""
    return a + b

@tool
def subtract_numbers(a:float, b:float) -> float:
    """subtract two numbers and return their difference"""
    return a - b

@tool
def multiply_numbers(a:float,b:float) -> float:
    """multiply two numbers and return their product"""
    return a * b

@tool
def divide_numbers(a:float,b:float) -> float:
    """Divide the first number by second number"""

    if b==0:
        raise ValueError("Cannot divide by zero.")
    return a/b
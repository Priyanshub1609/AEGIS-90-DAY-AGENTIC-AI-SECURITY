# Expense Categorizer

## Overview
A Python-based expense management application that records, categorizes and summarizes personal expenses.

## Features
- Add expenses with descriptions, amounts and categories.
- Validate expense inputs.
- Categorize expenses into Food, Travel, Shopping, Bills and Other.
- Calculate total and average expenses.
- Generate category-wise spending summaries.
- Generate readable expense reports.
- Automated testing using pytest.

## Technology
- Python
- Pytest

## Installation
```bash
pip install -r requirements.txt
```

## Run the application
```bash
python main.py
```

## Run automated tests
```bash
pytest -v
```

## Project Structure
```text
Expense-Categorizer/
├── main.py
├── expense_categorizer.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
└── tests/
    ├── __init__.py
    └── test_expense_categorizer.py
```

## Security
- Input validation prevents invalid expense records.
- Local environment files are excluded from Git.
- No API credentials are required.

## Project
Day 3 Independent Project — 90-Day Agentic AI & Security Engineering Course.

# AEGIS Configuration Engine

## Overview
AEGIS Configuration Engine is a reusable Python configuration management system designed to manage application settings safely and reliably.

## Features
- Environment variable management using python-dotenv.
- Default configuration values.
- Application settings validation.
- Timeout validation.
- Startup validation.
- Automated testing using pytest.

## Technology Stack
- Python
- python-dotenv
- pytest

## Project Structure
```text
AEGIS-Configuration-Engine/
├── main.py
├── config.py
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── tests/
    ├── __init__.py
    └── test_config.py
```

## Installation
```bash
pip install -r requirements.txt
```

## Configuration
Create a local `.env` file using `.env.example` as a template.

Never upload your actual `.env` file or API keys to GitHub.

## Run Application
```bash
python main.py
```

## Run Tests
```bash
pytest -v
```

## Security
- Private environment configuration is excluded from Git.
- Invalid configuration is rejected.
- Application startup requires successful validation.

## Project
Part of the 90-Day Agentic AI & Security Engineering Course.

**Project:** AEGIS Configuration Engine
**Version:** 1.0

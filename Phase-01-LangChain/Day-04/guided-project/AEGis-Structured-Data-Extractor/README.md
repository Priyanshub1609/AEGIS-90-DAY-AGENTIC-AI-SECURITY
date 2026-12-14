# AEGIS Structured Data Extractor

## Overview
AEGIS Structured Data Extractor is a beginner-friendly AI application that extracts candidate information from unstructured text and converts it into validated structured JSON.

## Technologies
- Python
- LangChain
- Google Gemini
- Pydantic
- Pytest

## Features
- AI-powered candidate information extraction
- Structured output using Pydantic
- Field validation
- JSON serialization
- Error handling
- Automated tests

## Project Structure
```text
AEGIS-Structured-Data-Extractor/
├── main.py
├── schemas.py
├── llm_engine.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/
    └── test_schemas.py
```

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

## Run the Application

```bash
python main.py
```

## Run Tests

```bash
pytest -v
```

## Security
- API keys are stored in environment variables.
- `.env` is excluded from Git.
- Pydantic validates extracted data.

## Project Status
Core application implemented and automated schema tests passing.
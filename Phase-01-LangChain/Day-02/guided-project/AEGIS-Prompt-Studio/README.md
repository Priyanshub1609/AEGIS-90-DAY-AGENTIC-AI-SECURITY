
# AEGIS Prompt Studio

A reusable AI prompt management application powered by
LangChain and Google Gemini.

## Features

- Reusable chat prompt templates
- Dynamic prompt variables
- Gemini integration
- Interactive command-line interface
- Input validation
- Error handling
- Automated unit testing

## Technology Stack

- Python
- LangChain
- Google Gemini
- python-dotenv
- unittest

## Project Structure

```text
AEGIS-Prompt-Studio/
├── main.py
├── prompt_manager.py
├── llm_engine.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/
    ├── __init__.py
    ├── test_prompt_manager.py
    └── test_llm_engine.py
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure:

```text
GOOGLE_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

## Run the Application

```bash
python main.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Project Goal

To create a reusable prompt management system
that helps AEGIS generate structured and
consistent AI responses.

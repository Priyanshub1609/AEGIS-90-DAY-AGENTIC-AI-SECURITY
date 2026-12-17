# FAQ Support Agent

## Overview
An AI-powered customer-support agent built using Python, LangChain and Google Gemini. It answers customer questions using an approved FAQ knowledge base.

## Features
- FAQ knowledge base containing five topics
- Keyword-based FAQ retrieval
- LangChain tool integration
- Gemini-powered responses
- Interactive command-line interface
- Safe handling of unknown questions
- Automated tests using pytest

## Technology Stack
- Python
- LangChain
- Google Gemini
- python-dotenv
- pytest

## Project Structure
```text
FAQ-Support-Agent/
├── tests/
│   └── test_faq_tools.py
├── faq_data.py
├── faq_tools.py
├── config.py
├── agent.py
├── main.py
└── README.md
```

## Setup
1. Activate the project's virtual environment.
2. Configure the Google API key in the repository-level `.env` file.
3. Install the required dependencies.
4. Run the application:

```bash
python main.py
```

## Run Tests

```bash
python -m pytest tests/ -v
```

Expected result: 7 tests passed.

## Security
- Uses approved FAQ information.
- Does not invent unsupported company policies.
- Does not claim to execute actions without authorized tools.
- Keeps API credentials outside source code.

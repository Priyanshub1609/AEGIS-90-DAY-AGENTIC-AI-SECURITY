
# Utility AI Assistant

An AI-powered utility assistant built using Python, LangChain, and Google Gemini. It intelligently selects tools to perform calculations, convert measurement units, convert currencies using exchange-rate data, and retrieve current weather information.

## Features

- **Calculator:** Addition, subtraction, multiplication, and division.
- **Unit Converter:** Length, weight, and temperature conversions.
- **Currency Converter:** Retrieves exchange rates using the Frankfurter API.
- **Weather Assistant:** Retrieves current weather information using Open-Meteo.
- **AI Agent:** Uses Gemini and LangChain to select the appropriate tool.
- **Interactive CLI:** Ask questions in natural language through the terminal.
- **Automated Testing:** Pytest-based test suite.

## Tech Stack

- Python
- LangChain
- Google Gemini
- Requests
- Frankfurter API
- Open-Meteo API
- Pytest

## Project Structure

```text
Utility-Assistant/
│
├── agent.py
├── main.py
├── config.py
├── utility_tools.py
├── requirements.txt
├── README.md
│
└── tests/
    └── test_utility_tools.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Priyanshub1609/AEGIS-90-DAY-AGENTIC-AI-SECURITY.git
```

Navigate to the project directory:

```bash
cd Phase-01-LangChain/Day-05/independent-project/Utility-Assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
MODEL_NAME=gemini-3.5-flash-lite
```

Never publish your actual API key.

## Run the Assistant

```bash
python main.py
```

## Example Questions

```text
What is 250 multiplied by 48?

Convert 5 km into metres.

Convert 100 USD into INR.

What's the weather in Delhi?
```

## Run Automated Tests

```bash
python -m pytest -v
```

## API Services

- Frankfurter: https://frankfurter.dev/
- Open-Meteo: https://open-meteo.com/

## Project Status

Core tools and Gemini agent integration implemented.
Automated test suite: 10 tests passed.

## Author

Priyanshu

## License

This project is available for educational and learning purposes.

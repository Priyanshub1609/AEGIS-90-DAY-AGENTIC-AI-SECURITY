# AEGIS Multi-Provider Model Lab

## Overview
AEGIS Multi-Provider Model Lab is a LangChain-based application that connects multiple AI model providers through a common model factory.

## Features
- Google Gemini integration.
- Local Ollama integration.
- Centralized model registry.
- Dynamic provider selection.
- Default provider selection.
- Consistent response formatting.
- Automated unit tests.
- Basic error handling.

## Architecture

- `config.py` — Loads environment variables and model settings.
- `model_registry.py` — Defines supported providers and models.
- `model_factory.py` — Creates the selected chat model.
- `main.py` — Runs the interactive application.
- `tests/` — Contains automated tests.

## Requirements
- Python 3.14+
- LangChain
- langchain-google-genai
- langchain-ollama
- python-dotenv
- pytest
- Ollama (for local model execution)

## Configuration

The application uses the existing root `.env` file.

Required variable:

`GOOGLE_API_KEY=your_google_api_key`

Optional variable:

`DEFAULT_PROVIDER=gemini`

Never commit API keys or `.env` files.

## Run the application

```bash
python main.py
```

Choose Gemini or Ollama, or press Enter to use the default provider.

## Run tests

```bash
python -m pytest -v
```

## Security considerations
- API credentials are loaded from environment variables.
- API keys must never be committed to GitHub.
- Unsupported providers are rejected.
- Provider failures are reported to the user.
- Local Ollama models can run without sending prompts to a cloud model provider.

## Project status

Guided Day 7 project — Multi-Provider Model Lab.

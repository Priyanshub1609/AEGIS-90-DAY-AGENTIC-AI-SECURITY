# AEGIS Research Q&A Assistant

## Overview

A command-line AI research assistant built using Python,
LangChain and Google Gemini.

## Features

- Interactive research questions
- Structured AI-generated answers
- Multiple questions in one session
- Empty-input validation
- Graceful exit
- API error handling
- Secure environment variable management

## Technologies

- Python
- LangChain
- Google Gemini
- python-dotenv
- pytest

## Installation

Install dependencies:

pip install langchain langchain-google-genai python-dotenv pytest

## Configuration

Create a .env file and configure:

GOOGLE_API_KEY=your_actual_api_key

## Run

python main.py

## Test

pytest -v

## Security

Never upload your actual .env file or API key to GitHub.
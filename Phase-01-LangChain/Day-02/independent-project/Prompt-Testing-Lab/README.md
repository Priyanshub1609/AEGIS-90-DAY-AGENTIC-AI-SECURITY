# Prompt Testing Lab

## Overview
Prompt Testing Lab is a Python-based AI application that compares different prompt engineering approaches using Google Gemini and LangChain.

It evaluates AI-generated responses against predefined criteria and generates a performance comparison report.

## Features
- Five predefined AI test scenarios.
- Basic and Structured prompt templates.
- Google Gemini integration.
- Automated response evaluation.
- Accuracy, clarity and relevance scoring.
- Prompt performance comparison.
- Text-based evaluation reports.
- Automated unit tests using Python unittest.

## Technology Stack
- Python
- LangChain
- Google Gemini
- python-dotenv
- unittest

## Project Structure
```text
Prompt-Testing-Lab/
├── main.py
├── prompt_manager.py
├── test_cases.py
├── llm_engine.py
├── evaluator.py
├── report_generator.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/
    ├── __init__.py
    └── test_prompt_testing_lab.py
```

## Installation

Clone the repository and navigate to this project directory.

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

## Run the Application

```bash
python main.py
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Evaluation Method

Each AI response is evaluated on a 10-point scale:

| Criterion | Maximum Score |
|---|---:|
| Accuracy | 4 |
| Clarity | 3 |
| Relevance | 3 |
| Total | 10 |

The evaluator uses Gemini as an AI judge. Scores are estimates and should be reviewed rather than treated as verified facts.

## Output

The application generates:

`prompt_testing_report.txt`

The report contains:
- Average score for each prompt.
- Individual test results.
- Evaluation feedback.

## Learning Objectives
- Understand prompt engineering.
- Build reusable LangChain prompt templates.
- Integrate Google Gemini.
- Evaluate LLM responses.
- Compare prompt performance.
- Generate automated testing reports.

## Author
Priyanshu

**Project:** Day 2 Independent Project — 90-Day Agentic AI & Security Engineering Challenge.

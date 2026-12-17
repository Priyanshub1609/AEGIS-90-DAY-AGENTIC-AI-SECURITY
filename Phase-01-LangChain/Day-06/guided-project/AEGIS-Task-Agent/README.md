# AEGIS Task Agent

## Overview
AEGIS Task Agent is a beginner-friendly AI agent built using LangChain and Google Gemini. It creates task plans, calculates costs, and uses middleware to enforce security restrictions.

## Features
- AI-powered task planning
- Automatic task cost calculation
- LangChain tool calling
- Middleware-based security monitoring
- Restricted tool execution blocking
- Interactive command-line interface
- Automated unit testing with pytest

## Technology Stack
- Python 3.14
- LangChain
- Google Gemini
- python-dotenv
- pytest

## Project Structure
```text
AEGIS-Task-Agent/
├── tests/
│   └── test_task_tools.py
├── agent.py
├── config.py
├── middleware.py
├── task_tools.py
├── main.py
└── README.md
```

## Setup

1. Activate the project's virtual environment.
2. Ensure your root `.env` file contains the required Google API key.
3. Install the project dependencies.
4. Run the application:

```bash
python main.py
```

## Available Tools
- `create_task_plan`: Creates a step-by-step task plan.
- `calculate_task_cost`: Calculates total task cost.
- `delete_file`: Demonstration-only restricted tool. It does not delete files and is blocked by security middleware.

## Security
The middleware monitors tool execution and blocks restricted tools before execution. The agent is instructed not to bypass or retry blocked actions.

## Testing

Run:

```bash
python -m pytest tests/ -v
```

Expected result: 5 tests passed.

## Learning Objective
Understand agent execution, tool calling, middleware interception, security enforcement, and automated testing.

# AEGIS Calculator Agent

An AI-powered calculator agent built using Python, LangChain and Google Gemini. AEGIS understands natural-language mathematical questions, selects the appropriate calculator tool, executes the calculation and returns a human-readable answer.

This project demonstrates how to build a tool-using AI agent with LangChain's `create_agent` architecture.

## 🚀 Features

- Natural-language mathematical queries.
- Addition, subtraction, multiplication and division.
- Automatic tool selection by Gemini.
- Actual Python function execution through LangChain tools.
- Structured tool definitions using the `@tool` decorator.
- Division-by-zero protection.
- Human-readable AI responses.
- Interactive command-line interface.
- Error handling.
- Automated testing using Pytest.

## 🛠️ Technologies Used

- Python 3.14+
- Google Gemini API
- LangChain
- langchain-google-genai
- Pydantic
- Pytest
- python-dotenv

## 📁 Project Structure

```text
AEGIS-Calculator-Agent/
│
├── main.py
├── agent.py
├── calculator_tools.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── tests/
    └── test_calculator_tools.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Priyanshub1609/AEGIS-90-DAY-AGENTIC-AI-SECURITY.git
```

### 2. Navigate to the project directory

```bash
cd "AEGIS-90-DAY-AGENTIC-AI-SECURITY/Phase-01-LangChain/Day-05/guided-project/AEGIS-Calculator-Agent"
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Environment Configuration

Create a `.env` file in the project directory.

Add your Gemini API configuration:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
MODEL_NAME=gemini-3.5-flash-lite
```

Never upload your actual API key or `.env` file to GitHub.

## ▶️ Run the Application

Execute:

```bash
python main.py
```

AEGIS will start an interactive command-line session.

Type a mathematical question and receive an answer.

Type `exit` to stop the application.

## 🧮 Available Calculator Tools

| Tool | Function | Example |
|---|---|---|
| Addition | `add_numbers` | 25 + 15 |
| Subtraction | `subtract_numbers` | 50 - 20 |
| Multiplication | `multiply_numbers` | 12 × 8 |
| Division | `divide_numbers` | 100 ÷ 4 |

## 💬 Example Questions

```text
What is 250 multiplied by 48?

Add 450 and 350.

Subtract 175 from 500.

Divide 1000 by 25.
```

### Example Output

```text
You: What is 250 multiplied by 48?

AEGIS is calculating...

[AEGIS Tool Selected: multiply_numbers]
[Tool Executed: multiply_numbers]

AEGIS: 250 multiplied by 48 is 12,000.
```

## 🧪 Automated Testing

Run the calculator tool tests:

```bash
pytest -v tests/test_calculator_tools.py
```

### Test Coverage

1. Addition functionality.
2. Subtraction functionality.
3. Multiplication functionality.
4. Division functionality.
5. Division-by-zero error handling.

**Test Results: 5/5 Passed**

## 🧠 System Architecture

1. **main.py:** Provides the interactive command-line interface.
2. **agent.py:** Initializes Gemini and creates the LangChain agent.
3. **calculator_tools.py:** Defines four mathematical tools using the `@tool` decorator.
4. **config.py:** Loads and validates environment configuration.
5. **tests/test_calculator_tools.py:** Tests the calculator functions.

### Agent Execution Flow

User Question → Gemini Agent → Tool Selection → Python Tool Execution → Tool Result → Gemini Final Response.

## 🔒 Security Considerations

- API keys are stored in environment variables.
- `.env` is excluded from Git.
- `.venv` and cache files are excluded from Git.
- Division by zero is explicitly rejected.
- Errors are handled by the application.

## 🎯 Learning Objectives

This project demonstrates practical understanding of:

- LangChain tools and the `@tool` decorator.
- AI tool calling and function execution.
- Gemini integration with LangChain.
- LangChain `create_agent`.
- Tool selection and execution flow.
- Python exception handling.
- Automated testing with Pytest.
- Environment variable management.

## 🔮 Future Improvements

- Scientific calculator tools.
- Unit conversion.
- Currency conversion.
- Mathematical expression parsing.
- Conversation memory.
- Voice-controlled calculator.
- Integration with the AEGIS personal AI assistant.

## 👨‍💻 Author

**Priyanshu**

GitHub: https://github.com/Priyanshub1609

Project: AEGIS — 90-Day Agentic AI & Security Engineering Challenge

---

*Built as part of Day 5: LangChain Tools & Function Calling.*
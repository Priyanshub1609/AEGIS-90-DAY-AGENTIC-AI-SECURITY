# AEGIS Job Profile Parser

An AI-powered Job Profile Parser built using Python, LangChain, Gemini and Pydantic. It extracts structured candidate information from unstructured text profiles and resumes using Gemini's structured output capabilities.

## 🚀 Features

- Extract candidate names and contact information.
- Identify technical and professional skills.
- Extract years of professional experience.
- Identify educational qualifications.
- Detect candidate professions.
- Generate structured JSON output.
- Validate extracted data using Pydantic.
- Handle missing information safely.
- Reject invalid input and negative experience values.
- Handle API and extraction errors.
- Automated schema validation using Pytest.

## 🛠️ Technologies Used

- Python 3.14+
- Google Gemini API
- LangChain
- langchain-google-genai
- Pydantic
- Pytest
- JSON

## 📁 Project Structure

```text
Job Profile Parser/
│
├── main.py
├── parser.py
├── schemas.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── tests/
    └── test_schemas.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Priyanshub1609/AEGIS-90-DAY-AGENTIC-AI-SECURITY.git
```

Navigate to the project directory:

```bash
cd "AEGIS-90-DAY-AGENTIC-AI-SECURITY/Phase-01-LangChain/Day-04/independent-project/Job Profile Parser"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Environment Configuration

Create a `.env` file in the project directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
MODEL_NAME=gemini-3.5-flash-lite
```

**Security:** Never upload your `.env` file or API key to GitHub.

## ▶️ Run the Application

Execute:

```bash
python main.py
```

Paste a candidate's resume or professional profile when prompted.

## 📊 Example Input

```text
Rahul Sharma is a Data Analyst with 2 years of experience.
He knows Python, SQL, Excel and Power BI.
He completed B.Tech in Computer Science.
His email is rahul@example.com.
```

## 📤 Example Output

```json
{
    "name": "Rahul Sharma",
    "email": "rahul@example.com",
    "phone": null,
    "skills": [
        "Python",
        "SQL",
        "Excel",
        "Power BI"
    ],
    "experience_years": 2,
    "education": "B.Tech in Computer Science",
    "profession": "Data Analyst"
}
```

## 🧪 Run Automated Tests

Execute:

```bash
pytest -v tests/test_schemas.py
```

### Test Coverage

- Valid candidate data.
- Missing optional fields.
- Negative experience validation.
- Missing required candidate name.
- Default empty skills list.

**Current result: 5/5 schema tests passed.**

## 🧠 Project Architecture

1. **main.py:** Provides the interactive command-line interface.
2. **parser.py:** Connects Gemini with LangChain structured output.
3. **schemas.py:** Defines the Pydantic candidate data model.
4. **config.py:** Manages environment configuration.
5. **tests/test_schemas.py:** Validates candidate schema behavior.

## 🎯 Learning Objectives

This project demonstrates practical understanding of:

- Pydantic data models.
- Structured LLM outputs.
- LangChain integration with Gemini.
- JSON Schema generation.
- Data validation and error handling.
- Automated testing with Pytest.
- Environment variable management.

## 🔮 Future Improvements

- PDF and DOCX resume parsing.
- Batch candidate processing.
- Candidate skill matching.
- Job description matching.
- Candidate ranking and scoring.
- Database integration.
- Web-based interface.

## 👨‍💻 Author

**Priyanshu**

AEGIS — Agentic AI & Security Engineering Challenge

GitHub: https://github.com/Priyanshub1609

---

*Built as part of the AEGIS 90-Day Agentic AI & Security Engineering Challenge.*
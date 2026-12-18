from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

REPORTS_DIR = PROJECT_DIR / "reports"

REPORTS_DIR.mkdir(exist_ok=True)

BENCHMARK_MODELS = {
    "gemini": {
        "provider": "gemini",
        "model": "gemini-3.5-flash-lite"
    },
    "llama": {
        "provider": "ollama",
        "model": "llama3.2:3b"
    },
    "qwen": {
        "provider": "ollama",
        "model": "qwen2.5:3b"
    }
}

BENCHMARK_QUESTIONS = [
    "Explain artificial intelligence in three simple points.",
    "What is the difference between AI and machine learning?",
    "Explain why cybersecurity is important."
]

BENCHMARK_REPEATS = 3
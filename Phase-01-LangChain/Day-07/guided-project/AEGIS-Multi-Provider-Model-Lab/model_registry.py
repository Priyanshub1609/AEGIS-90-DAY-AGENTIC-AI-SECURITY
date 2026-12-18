from config import GEMINI_MODEL

MODEL_REGISTRY = {
    "gemini": {
        "provider": "google",
        "model": GEMINI_MODEL,
        "available": True
    },

    "ollama": {
        "provider": "ollama",
        "model": "llama3.2:3b",
        "available": True
    }
}
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

from config import GOOGLE_API_KEY
from model_registry import MODEL_REGISTRY

def create_model(provider:str):
    provider = provider.lower()

    if provider not in MODEL_REGISTRY:
        raise ValueError(
            f"Unsupported provider: {provider}"
        )

    model_config = MODEL_REGISTRY[provider]

    if provider == "gemini":
        if not GOOGLE_API_KEY:
            raise ValueError("Google API key is missing.")

        return ChatGoogleGenerativeAI(
            model = model_config["model"],
            google_api_key = GOOGLE_API_KEY
        )

    if provider == "ollama":
        return ChatOllama(
            model = model_config["model"],
            temperature=0
        )
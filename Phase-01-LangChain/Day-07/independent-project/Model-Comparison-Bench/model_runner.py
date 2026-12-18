from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

from config import BENCHMARK_MODELS
from dotenv import load_dotenv
import os

load_dotenv()


def create_model(model_key: str):

    if model_key not in BENCHMARK_MODELS:
        raise ValueError(f"Unknown model: {model_key}")

    config = BENCHMARK_MODELS[model_key]

    if config["provider"] == "gemini":

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("Google API key is missing.")

        return ChatGoogleGenerativeAI(
            model=config["model"],
            google_api_key=api_key
        )

    if config["provider"] == "ollama":

        return ChatOllama(
            model=config["model"],
            temperature=0
        )

    raise ValueError("Unsupported provider.")
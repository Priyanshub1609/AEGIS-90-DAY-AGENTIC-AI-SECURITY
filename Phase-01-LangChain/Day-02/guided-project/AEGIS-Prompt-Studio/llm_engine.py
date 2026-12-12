
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from config import (
    GOOGLE_API_KEY,
    GEMINI_MODEL,
    TEMPERATURE
)

load_dotenv()


def create_llm():
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key is missing. Check your .env file."
        )

    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=TEMPERATURE
    )


def generate_response(messages):
    llm = create_llm()

    try:
        response = llm.invoke(messages)

        if not response.content:
            raise RuntimeError("Gemini returned an empty response.")

        return response.content

    except Exception as error:
        raise RuntimeError(
            "Gemini request failed. Check your internet connection, "
            "model availability and API configuration."
        ) from error

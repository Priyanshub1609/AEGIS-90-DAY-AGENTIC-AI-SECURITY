import os

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Application settings
APP_NAME = "AEGIS Prompt Studio"
APP_VERSION = "1.0.0"

# Gemini configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = "gemini-3.5-flash-lite"
TEMPERATURE = 0.3


def validate_config():
    """Check whether required configuration is available."""

    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Check your .env file."
        )

    return True
import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME","AEGIS")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gemini-3.5-flash-lite"
)

DEBUG = os.getenv("DEBUG","False").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT","30"))

def validate_config(APP_NAME, MODEL_NAME, TIMEOUT):

    if not APP_NAME or not APP_NAME.strip():
        raise ValueError("APP_NAME cannot be empty.")

    if not MODEL_NAME or not MODEL_NAME.strip():
        raise ValueError("MODEL_NAME cannot be empty.")

    if not isinstance(TIMEOUT, int) or isinstance(TIMEOUT, bool) or TIMEOUT <= 0:
        raise ValueError("TIMEOUT must be a positive integer.")

    return True
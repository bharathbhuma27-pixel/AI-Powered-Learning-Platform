
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
).strip()


def check_api_key():
    return bool(GEMINI_API_KEY)


def get_gemini_client():

    if not check_api_key():
        raise ValueError(
            "Gemini API key is missing. Check your .env file."
        )

    return genai.Client(
        api_key=GEMINI_API_KEY
    )

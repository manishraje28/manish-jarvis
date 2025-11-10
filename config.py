import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")


def _load_api_key() -> str:
    key = os.getenv("GROQ_API_KEY")
    if not key:
        raise ValueError(
            "Set the GROQ_API_KEY environment variable or update config.py with a valid key."
        )
    return key


apikey = _load_api_key()


import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gemini-3.5-flash-lite"
)

TEMPERATURE = float(
    os.getenv("TEMPERATURE", "0.2")
)

VECTOR_DB_PATH = os.getenv(
    "VECTOR_DB_PATH",
    str(PROJECT_ROOT / "vector_db")
)

TOP_K = int(os.getenv("TOP_K", "3"))


def validate_config():

    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. "
            "Please configure it in the .env file."
        )

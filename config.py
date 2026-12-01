from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")

BASE_URL = "https://api.groq.com/openai/v1"


if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY nahi mili! .env file me key daalo: GROQ_API_KEY=gsk_..."
    )


client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL,
)

from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv(override=True)  # Load variables from .env

def pick_llm(level: str):
    level = level.lower()

    if level == "low":
        llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0
        )

    elif level == "medium":
        llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0
        )

    elif level == "high":
        llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0,
            reasoning_effort="high"
        )

    else:
        raise ValueError(
            "Invalid level. Choose from 'low', 'medium', or 'high'."
        )

    return llm
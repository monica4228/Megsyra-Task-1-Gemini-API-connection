import os
from google import genai

# Gemini model configuration
MODEL_NAME = "gemini-3.5-flash-lite"


def create_gemini_client():
    """
    Create and return a Gemini API client.
    The API key is retrieved securely from an environment variable.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is not configured."
        )

    client = genai.Client(api_key=api_key)

    return client

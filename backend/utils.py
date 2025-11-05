import re
import requests
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
}

# ---------- Sensitive Data Detection ----------
def detect_sensitive_data(text):
    """Detect possible sensitive info like phone numbers or emails."""
    pattern = r"(\b\d{10}\b|@\w+\.\w+)"
    return bool(re.search(pattern, text))


# ---------- Generate AI Response ----------
def generate_response(context, query):
    """Generate AI response using OpenRouter (DeepSeek Chimera Free Model)."""
    prompt = f"""
You are an explainable and responsible AI assistant.
Context: {context}
User Query: {query}

Answer the query clearly and step-by-step.

Also include:
1. Explanation of how you found the answer.
2. Confidence level (High/Medium/Low).
    """

    payload = {
        "model": "tngtech/deepseek-r1t-chimera:free",  # ✅ Free model
        "messages": [
            {"role": "system", "content": "You are an explainable and responsible AI assistant."},
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(
            f"{BASE_URL}/chat/completions",
            headers=HEADERS,
            json=payload,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        return data["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        print(f"🔴 Error generating response from OpenRouter: {e}")
        return "⚠️ Unable to generate response. Please check internet or API key."

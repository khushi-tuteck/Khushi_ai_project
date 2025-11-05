from backend.database import add_data_to_chroma
import os, requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
}

def load_policy_data():
    """Load company policies and create embeddings"""
    with open("data/company_policies.txt", "r", encoding="utf-8") as f:
        docs = f.readlines()

    ids = [str(i) for i in range(len(docs))]

    add_data_to_chroma(docs, ids)

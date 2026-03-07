# modules/embeddings.py

import sys
import os

# Add project root to path (needed for Streamlit Cloud)
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from config import OPENAI_API_KEY, EMBED_MODEL
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

def get_embedding(text: str):
    """
    Get embedding vector for a given text using OpenAI embeddings API
    """
    try:
        response = client.embeddings.create(
            model=EMBED_MODEL,
            input=text
        )
        return response.data[0].embedding
    except Exception as e:
        print(f"Error creating embedding: {e}")
        return None
# modules/embeddings.py
import sys
import os

# Add root project folder to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Now import config safely
import config
from openai import OpenAI

# Use keys from config
OPENAI_API_KEY = config.OPENAI_API_KEY
EMBED_MODEL = config.EMBED_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def get_embedding(text: str):
    """Return embedding vector for a given text"""
    try:
        response = client.embeddings.create(
            model=EMBED_MODEL,
            input=text
        )
        return response.data[0].embedding
    except Exception as e:
        print(f"Error creating embedding: {e}")
        return None
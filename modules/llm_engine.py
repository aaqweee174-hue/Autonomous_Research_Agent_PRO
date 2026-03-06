from openai import OpenAI
from config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_answer(question, context):

    prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}

If answer not found say:
"I don't know."
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_ai(user_message, context):
    prompt = f"""
You are an assistant for a massage center.

Use the information below to answer user questions.

KNOWLEDGE BASE:
{context}

USER MESSAGE:
{user_message}

Answer in a helpful, short, natural tone.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
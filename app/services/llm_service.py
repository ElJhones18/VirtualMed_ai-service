import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_triage_response(message: str) -> str:
    """
    Base para integración futura con LangChain o GPT.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a medical triage assistant."},
            {"role": "user", "content": message}
        ]
    )

    return response.choices[0].message.content
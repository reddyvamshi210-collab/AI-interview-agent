from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

MODEL_NAME = "gpt-4o-mini"
TEMPERATURE = 0.7

def get_llm_response(query):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": query}
        ],
        temperature=TEMPERATURE
    )
    return response.choices[0].message.content
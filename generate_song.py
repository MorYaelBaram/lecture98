from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-5.6",
    input="Write the lyrics for a short, upbeat song about coding in Python.",
)

print(response.output_text)

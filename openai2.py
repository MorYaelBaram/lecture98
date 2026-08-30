from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(model="gpt-5.6", input="Write a short bedtime story about a unicorn.")

print(response.output_text)
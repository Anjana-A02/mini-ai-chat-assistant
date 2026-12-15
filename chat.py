import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

user_prompt = input("Prompt: ")
system_prompt = "Limit your answer to one sentence."
response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user","content":user_prompt}
    ]
)

print(response.choices[0].message.content)

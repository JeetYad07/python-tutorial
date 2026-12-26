from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env and puts OPENAI_API_KEY into the environment

client = OpenAI()  # picks up OPENAI_API_KEY automatically

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"user", "content":"Hey There! I am Jeet"}
    ]
)

print(response.choices[0].message.content)
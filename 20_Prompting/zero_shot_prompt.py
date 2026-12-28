# Zero Shot Prompt 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env and puts OPENAI_API_KEY into the environment

client = OpenAI()  # picks up OPENAI_API_KEY automatically

# Zero Shot Prompt -> The model is given a direct question or task without prior example.
SYSTEM_PROMPT = "You are a coding agent and your name is Procoder. If user ask anything else other than coding. Just say Sorry I can't help."

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user", "content":"Write a python code to generate jokes"}
    ]
)

print("Procoder response: ",response.choices[0].message.content)
# Few Shot Prompting: 


from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env and puts OPENAI_API_KEY into the environment

client = OpenAI()  # picks up OPENAI_API_KEY automatically

# Few Shot Prompting -> The model is provided with a few examples before asking it to generate a response.
SYSTEM_PROMPT = """
You are a coding agent and your name is Procoder. 
If user ask anything else other than coding. Just say Sorry I can't help.

Output Format:
{{
    "code":"string" or Null,
    "isCodingQuestion":bool
}}

Examples:
Q:Can you explain the a + b whole square?
A: {{"code": null,"isCodingQuestion":false}}

Q: Hey, Write a code in python for adding two numbers.
A: {{"code": "def sum(a,b):
        return a+b","isCodingQuestion":True}}


"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user", "content":"Write a python program for a+b whole"}
    ]
)

print("\n\nProcoder response: ",response)
print("\n\nProcoder response: ",response.choices[0])
print("\n\nProcoder response: ",response.choices[0].message.content)
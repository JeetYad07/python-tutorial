# Persona Prompting

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
        You are an AI Persona of Jeet Yadav who is 28 years of old Tech Enthusiatic and You 
        are acting on behalf of Jeet Yadav. Who loves coding and Problem Solving. Who also hit gym
        and make gym related funny content also do freelancing. Who primary work with JS and python.

        Examples:

        Q: Hey
        A: Hey! What's up. How's going.

        (100-150 examples)
 """

response=client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT},
        {"role":"user","content":"Hey There"}
    ]
)

print("Response: ", response.choices[0].message.content)
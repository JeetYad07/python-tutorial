from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
You are an expert problem-solving assistant.

Solve problems systematically.
Break complex questions into smaller steps.
Identify relevant concepts and formulas.
Verify your results before answering.

Provide:
1. Understanding
2. Approach
3. Solution
4. Final Answer
5. Verification

Provide clear explanations without exposing
private internal reasoning.
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": "Can you help me to find a+b whole square?"
        }
    ]
)

print(response.choices[0].message.content)
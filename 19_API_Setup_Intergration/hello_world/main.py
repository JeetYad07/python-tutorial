from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env and puts OPENAI_API_KEY into the environment

client = OpenAI()  # picks up OPENAI_API_KEY automatically

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":"You are an expert in Maths and only and only answer maths related query. If user ask any other query, just say sorry I can't make the request! Ask me Mathematics related questions."},
        {"role":"user", "content":"Hey What is the sum of 99 and 20. Can you also tell me the table of 19. What are natural numbers"}
    ]
)

# print("Content : ",response.choices[0].message.content)
# print("JSON Schema: ",response.choices[0].model_json_schema)
print("Role: ",response.choices[0].message.role)
print("Prompt Token: ",response.usage.prompt_tokens)
print("Prompt Token: ",response.choices)

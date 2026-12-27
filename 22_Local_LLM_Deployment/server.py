# from fastapi import FastAPI

# app = FastAPI()

# @app.get('/')
# def read_root():
#     return {"Hello":"World"}


from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(
  model='gemma4',
  messages=[
    {
      'role': 'user',
      'content': 'Why is the sky blue?',
    },
  ],
)
print(response['message']['content'])
# or access fields directly from the response object
print(response.message.content)
# 🔌 API Setup & Integration: Talking to an LLM from Python

> **The idea in one line:** an LLM lives on someone else's server. Your Python code sends it a **list of messages** over the internet, and it sends back **the next message** in the conversation.

In topic 18 you learned *how* an LLM works inside. This topic is about *using* one: getting an API key, keeping it secret, and making your first real calls to **OpenAI** and **Google Gemini**.

---

## 📂 What's in This Folder

| File | What it does |
|---|---|
| [`hello_world/main.py`](hello_world/main.py) | OpenAI: a "maths-only" assistant using a **system prompt** |
| [`hello_world/gemini_main.py`](hello_world/gemini_main.py) | Google Gemini: the same idea with Google's own SDK |
| `hello_world/.env` | Your secret API keys (**never committed**, ignored by `.gitignore`) |

---

## 🗺️ The Big Picture

```mermaid
sequenceDiagram
    participant You as 🐍 Your Python code
    participant SDK as 📦 SDK (openai / google-genai)
    participant API as ☁️ LLM server

    You->>SDK: messages = [system, user]
    SDK->>API: HTTPS request + API key
    Note over API: tokenize → Transformer → next token... (topic 18)
    API-->>SDK: JSON response
    SDK-->>You: response.choices[0].message.content
```

An **SDK** (Software Development Kit) is just a Python package that hides the HTTP details. Instead of building requests by hand, you call `client.chat.completions.create(...)`.

---

## 1️⃣ API Keys: Your Password to the Model

An **API key** is a long secret string (OpenAI keys start with `sk-`). Whoever has it can spend your money or use up your free quota.

### 🔐 The safe way: a `.env` file

```bash
# hello_world/.env   ← never commit this file
OPENAI_API_KEY=sk-...your key...
GEMINI_API_KEY=AIza...your key...
```

```python
from dotenv import load_dotenv
load_dotenv()          # reads .env and puts the keys into environment variables
```

The SDKs look for these **exact** variable names automatically:

| SDK | Variable it reads |
|---|---|
| `openai` | `OPENAI_API_KEY` |
| `google-genai` | `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) |

> 🐛 **Real bug from this folder:** the key was saved as `OPEN_API_KEY` (missing the "AI"), so the SDK said *"Missing credentials"*. One typo in the name and the key is invisible.

### ✅ Key safety checklist

- [x] Keys live in `.env`, never in `.py` files
- [x] `.env` is listed in `.gitignore`
- [x] Never paste a key into chat, screenshots, or videos
- [x] If a key leaks, **revoke it** in the dashboard and create a new one

---

## 2️⃣ Messages and Roles: How a Chat Is Structured

Every chat API takes a **list of messages**. Each message has a `role` and some `content`.

| Role | Who writes it | Purpose | Example |
|---|---|---|---|
| `system` | You, the developer | Rules and personality, set **before** the chat | "You only answer maths questions." |
| `user` | The person using your app | The question | "What is 99 + 20?" |
| `assistant` | The model | Its earlier replies (memory of the chat) | "99 + 20 = 119." |

```mermaid
flowchart LR
    S["⚙️ system<br/>'Only answer maths'"] --> U["🙋 user<br/>'99 + 20? Table of 19?'"]
    U --> M(("🤖 LLM"))
    M --> A["💬 assistant<br/>'119. 19, 38, 57...'"]
```

> 💡 **The model has no memory.** Each request is independent. To have a conversation, you send the *whole* message history every time, adding each new `assistant` reply to the list.

---

## 3️⃣ OpenAI: `hello_world/main.py`

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()            # 1. load the key from .env
client = OpenAI()        # 2. create a client (finds OPENAI_API_KEY itself)

response = client.chat.completions.create(   # 3. send the messages
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are an expert in Maths and only answer maths related queries. ..."},
        {"role": "user",   "content": "What is the sum of 99 and 20? Also the table of 19. What are natural numbers?"},
    ],
)

print(response.choices[0].message.content)   # 4. read the reply
```

### 🔍 Reading the response

The reply is a nested object. This is the path to the text:

```
response
 └── choices            ← a list (usually 1 item)
      └── [0]
           └── message
                ├── role:    "assistant"
                └── content: "99 + 20 = 119 ..."   ← what you print
```

Other useful fields: `response.usage.prompt_tokens`, `response.usage.completion_tokens` (what you are billed for), and `response.model`.

### 🧪 Try changing the user message

| User asks | What the system prompt makes it do |
|---|---|
| "What is 12 × 12?" | Answers: 144 |
| "Tell me a joke" | Refuses: "Sorry I can't make the request! Ask me Mathematics related questions." |
| "Maths joke please?" | 🤔 A grey area. Try it and see how strict the model is |

This is your first taste of **prompting**, which topic 20 covers in depth.

---

## 4️⃣ Google Gemini: `hello_world/gemini_main.py`

Gemini has a **free tier**, which makes it a good choice for practice. Get a key at [aistudio.google.com](https://aistudio.google.com).

```bash
uv pip install google-genai python-dotenv
```

The most common, stable way to call it:

```python
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()   # finds GEMINI_API_KEY itself

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain how AI works in 3 lines",
)
print(response.text)
```

Your file uses `client.interactions.create(...)` with `output_text`, which is Google's newer API. If it gives an error, switch to `generate_content` above.

### 🆓 Free Gemini models worth using

| Model | Good for |
|---|---|
| `gemini-3.8-flash` | Default everyday model |
| `gemini-3.5-flash-lite` | Fastest, simple tasks, bulk practice |
| `gemini-embedding-2` | Embeddings (topic 18!) |

Free limits are small (reports range from 20 to about 1,500 requests a day) and change often. Check the rate-limits page in AI Studio for your real numbers.

---

## 5️⃣ One Code, Many Providers

Many providers copy OpenAI's API format. So the **same `openai` code** works with them by changing only `base_url`, `api_key`, and `model`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
```

| Provider | `base_url` | Free? |
|---|---|---|
| OpenAI | *(default, leave out)* | ❌ paid |
| Google Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` | ✅ free tier |
| Groq | `https://api.groq.com/openai/v1` | ✅ free tier |
| OpenRouter | `https://openrouter.ai/api/v1` | ✅ `:free` models |
| Ollama (your Mac) | `http://localhost:11434/v1` | ✅ unlimited (topic 22) |

> 💡 Use `chat.completions.create` for code that should work everywhere. OpenAI's newer `responses.create` only works with OpenAI.

---

## ⚠️ Common Errors and Fixes

| Error message | Cause | Fix |
|---|---|---|
| `OpenAIError: Missing credentials` | Key not loaded | Call `load_dotenv()`, and check the variable name is exactly `OPENAI_API_KEY` |
| `ModuleNotFoundError: openai` | Installed in a different venv | Check which interpreter VS Code uses (`Cmd+Shift+P` → *Python: Select Interpreter*) |
| `401 Unauthorized` / `invalid_api_key` | Wrong or revoked key | Create a new key in the dashboard |
| `429 Too Many Requests` | Rate limit or no credit left | Wait a minute, use a `-lite` model, or add billing |
| `404 model not found` | Model name typo or retired | List models: `client.models.list()` |

---

## ▶️ Running the Code

```bash
cd 19_API_Setup_Intergration/hello_world
source ../../.venv/bin/activate
python main.py          # OpenAI (needs credit on your account)
python gemini_main.py   # Gemini (free tier)
```

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **API** | A way for one program to ask another program to do something |
| **API key** | A secret password that identifies you (and your bill) |
| **SDK** | A package that makes calling the API easy (`openai`, `google-genai`) |
| **Endpoint / base URL** | The web address the requests are sent to |
| **Rate limit** | Maximum requests per minute or per day |
| **Token usage** | How many tokens went in and out; this is what you pay for |
| **System prompt** | Hidden instructions that set the model's rules |
| **Stateless** | The server remembers nothing between requests |

---

## 🎯 Key Takeaways

1. An LLM call is just **messages in → one message out**.
2. Keep keys in `.env`, load them with `load_dotenv()`, and never commit them.
3. **system** sets the rules, **user** asks, **assistant** answers.
4. The model is **stateless**: send the full history for a real conversation.
5. Thanks to OpenAI-compatible endpoints, one piece of code can talk to many providers.

➡️ **Next:** [20_Prompting](../20_Prompting/Readme.md), where you learn how to write the messages well.

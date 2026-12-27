# 🖥️ Local LLM Deployment: Run an AI Model on Your Own Mac

> **The idea in one line:** instead of sending your messages to OpenAI or Google, you **download an open model** and run it on your own computer. It's free, private, works offline, and has no rate limits.

So far every LLM call went over the internet to someone else's server. In this topic the "server" is **your laptop**, and **Ollama** is the tool that makes it easy.

---

## 📂 What's in This Folder

| File | What it is |
|---|---|
| [`server.py`](server.py) | Chats with a local model through the `ollama` Python library (a FastAPI version is commented out at the top) |
| [`requirements.txt`](requirements.txt) | Exact package versions for this folder |
| `.venv/` | This folder's **own** virtual environment, made with `uv` (git-ignored) |

---

## 🗺️ The Big Picture

```mermaid
flowchart LR
    subgraph Cloud["☁️ Topics 19–20: cloud API"]
      P1["🐍 Python"] -- "internet + API key 💲" --> S1["OpenAI / Gemini servers"]
    end
    subgraph Local["🖥️ Topic 22: your Mac"]
      P2["🐍 Python"] -- "localhost:11434<br/>no key, no internet" --> O["🦙 Ollama"]
      O --> M[("📦 Model file<br/>on your disk")]
    end
```

### ☁️ Cloud vs 🖥️ Local

| | Cloud API (OpenAI, Gemini) | Local (Ollama) |
|---|---|---|
| 💲 Cost | Pay per token, or a small free tier | **Free**, unlimited |
| 🔒 Privacy | Your data goes to the provider | **Never leaves your Mac** |
| 📶 Internet | Required | Only to download the model |
| 🧠 Quality | Best models in the world | Smaller models, less clever |
| ⚡ Speed | Fast (big GPUs) | Depends on your RAM and chip |
| 🛠️ Setup | Just an API key | Install Ollama + download a model |

**Rule of thumb:** practise, experiment, and handle private data locally; use the cloud when you need top quality.

---

## 1️⃣ Install Ollama and Run Your First Model

```bash
brew install ollama        # 1. install the Ollama app
ollama serve               # 2. start the local server (leave this terminal open)
```

In a **second** terminal:

```bash
ollama pull llama3.2       # 3. download a model (~2 GB)
ollama run llama3.2        # 4. chat with it right in the terminal
>>> Why is the sky blue?
>>> /bye                   # exit
```

### 🧰 Ollama command cheat sheet

| Command | What it does |
|---|---|
| `ollama pull <model>` | Download a model |
| `ollama run <model>` | Chat in the terminal (downloads it first if needed) |
| `ollama list` | Show downloaded models and their sizes |
| `ollama ps` | Show models currently loaded in memory |
| `ollama stop <model>` | Unload a model to free RAM |
| `ollama rm <model>` | Delete a model from disk |

---

## 2️⃣ Choosing a Model That Fits Your Mac (8 GB RAM)

This is the most important decision. The whole model has to fit in memory **alongside** macOS, VS Code and Chrome. A model that's too big runs painfully slowly or crashes.

| Model tag | Download size | On an 8 GB Mac |
|---|---|---|
| `gemma3:1b` | ~0.8 GB | ✅ Very fast, basic answers |
| `llama3.2` (3B) | ~2 GB | ✅ **Recommended starting point** |
| `qwen2.5:3b` | ~2 GB | ✅ Good at code and maths |
| `gemma4:e2b` | ~7 GB | ⚠️ Tight: close other apps first |
| `gemma4` (= `gemma4:e4b`) | ~9.6 GB | ❌ Bigger than your RAM |

> ⚠️ **Heads-up for `server.py`:** it uses `model='gemma4'`. That tag points to the **e4b** build (about 9.6 GB), which won't fit in 8 GB. Use `gemma4:e2b` or `llama3.2` instead.

### 📏 Quick size formula

```
model size ≈ parameters × bytes per parameter

3B model at 4-bit (0.5 bytes) ≈ 3 × 0.5 = 1.5 GB  (+ some overhead ≈ 2 GB)
```

That's why **quantization** matters: Ollama models are stored with 4-bit numbers instead of 16-bit, making them about **4× smaller** with only a small loss in quality.

---

## 3️⃣ Calling a Local Model from Python: `server.py`

### Option A: the `ollama` library (what `server.py` uses)

```python
from ollama import chat, ChatResponse

response: ChatResponse = chat(
    model="llama3.2",
    messages=[{"role": "user", "content": "Why is the sky blue?"}],
)

print(response["message"]["content"])   # dictionary style
print(response.message.content)          # attribute style, same text
```

The `messages` list is **exactly the same** as in topics 19 and 20. Ollama applies the model's chat template for you (topic 21).

### Option B: the `openai` library pointed at Ollama

Ollama also speaks the OpenAI format, so the code you already wrote works locally by changing two lines:

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")  # key can be any text

response = client.chat.completions.create(
    model="llama3.2",
    messages=[{"role": "user", "content": "Why is the sky blue?"}],
)
print(response.choices[0].message.content)
```

💡 This means your prompting scripts from topic 20 can run **free and unlimited** on your Mac.

### ⚡ Streaming: show words as they're generated

```python
from ollama import chat

for chunk in chat(model="llama3.2",
                  messages=[{"role": "user", "content": "Tell me a short story"}],
                  stream=True):
    print(chunk.message.content, end="", flush=True)
```

Instead of waiting for the full answer, you print each piece as it arrives, the "typing" effect you see in ChatGPT.

---

## 4️⃣ Deploy It: Your Own Chat API with FastAPI

"Deployment" means letting **other programs** (a website, an app, a teammate) use your model. FastAPI wraps the model in a web API.

```mermaid
sequenceDiagram
    participant App as 📱 Browser / app
    participant API as ⚡ FastAPI (your server.py)
    participant Oll as 🦙 Ollama
    App->>API: POST /chat {"message": "Hi"}
    API->>Oll: chat(model, messages)
    Oll-->>API: reply text
    API-->>App: {"reply": "Hello! ..."}
```

```python
from fastapi import FastAPI
from pydantic import BaseModel
from ollama import chat

app = FastAPI()

class ChatRequest(BaseModel):        # Pydantic from topic 17 validates the input
    message: str

@app.get("/")
def read_root():
    return {"status": "Local LLM server is running 🦙"}

@app.post("/chat")
def chat_with_model(req: ChatRequest):
    response = chat(
        model="llama3.2",
        messages=[{"role": "user", "content": req.message}],
    )
    return {"reply": response.message.content}
```

Run it and try it:

```bash
uvicorn server:app --reload         # starts on http://127.0.0.1:8000
```

- Open **http://127.0.0.1:8000/docs** for FastAPI's automatic test page. Click `/chat`, then **Try it out**.
- Or from the terminal:

```bash
curl -X POST http://127.0.0.1:8000/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "Explain recursion in one line"}'
```

---

## 5️⃣ This Folder's Virtual Environment (uv)

This folder has its **own** `.venv` (Python 3.14), separate from the repo's root `.venv`.

```bash
cd 22_Local_LLM_Deployment
deactivate 2>/dev/null           # leave the root venv if it's active
source .venv/bin/activate

uv pip install -r requirements.txt   # rebuild the packages any time
```

> ⚠️ **Make VS Code use it**, or you'll get "module not found" errors: `Cmd+Shift+P` → **Python: Select Interpreter** → `./22_Local_LLM_Deployment/.venv/bin/python`.
>
> ⚠️ **`uv pip install` installs into whichever venv is active.** If the root `.venv` is active, packages land there instead. Activate this folder's venv first, or add `--python .venv/bin/python`.

---

## ⚠️ Common Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| `ConnectionError` / `Failed to connect to Ollama` | Ollama server isn't running | Run `ollama serve` (or open the Ollama app) |
| `model "gemma4" not found` | Model not downloaded | `ollama pull <model>` |
| Very slow, Mac freezes | Model too big for 8 GB RAM | Use a 1B–3B model, close other apps |
| `ModuleNotFoundError: ollama` | VS Code is using the wrong venv | Select this folder's `.venv` interpreter |
| Answers are worse than ChatGPT | Small local models are less capable | Expected: use clear prompts (topic 20) or a cloud model |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Local LLM** | A model running on your own computer |
| **Open-weight model** | A model whose files anyone can download (Llama, Gemma, Qwen, Mistral) |
| **Ollama** | A tool that downloads, runs and serves local models |
| **Inference** | Using a trained model to generate answers (not training it) |
| **Parameters (B)** | The model's learned numbers; "3B" = 3 billion |
| **Quantization** | Storing those numbers with fewer bits (e.g. 4-bit) to shrink the model |
| **localhost / 11434** | "This computer" / the port Ollama listens on |
| **Streaming** | Sending the reply piece by piece as it's generated |
| **Endpoint** | One URL of an API, like `/chat` |
| **FastAPI / uvicorn** | A Python web framework / the server program that runs it |

---

## 🎯 Key Takeaways

1. **Ollama** turns your Mac into an LLM server at `localhost:11434`: free, private, offline.
2. **Pick a model that fits your RAM.** On 8 GB, stay with 1B–3B models such as `llama3.2`.
3. The **same `messages` format** works locally, and even the `openai` library works with `base_url` changed.
4. **FastAPI** + Ollama = your own private ChatGPT-style API.
5. Keep each project's **venv** straight, and tell VS Code which one to use.

⬅️ **Previous:** [21_Prompt_Serialization_Instruction](../21_Prompt_Serialization_Instruction/Readme.md)

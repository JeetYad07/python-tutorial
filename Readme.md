# ☕ Chai aur Python: A Learning Journey

> From `print("Hello Chai")` to async event loops, one topic at a time and one cup at a time.

Every folder has its own **`Readme.md`** with plain-English explanations, chai-shop analogies, common mistakes and key takeaways.

---

## 🗺️ The Roadmap

### 🌱 Stage 1: Foundations

| # | Folder | What you'll learn |
|---|---|---|
| 01 | [`01_basics`](01_basics/Readme.md) | Strings, lists, tuples, dicts, how Python runs, mutable vs immutable |
| 02 | [`02_Conditionals`](02_Conditionals/Readme.md) | `if` / `elif` / `else`, the ternary, `match` (10 practice problems) |
| 03 | [`03_Loops`](03_Loops/Readme.md) | `for`, `while`, `range`, `break` / `continue` |
| 04 | [`04_iteration_tool`](04_iteration_tool/Readme.md) | What a `for` loop really does: `iter()`, `next()`, `StopIteration` |

### 🔧 Stage 2: Building Blocks

| # | Folder | What you'll learn |
|---|---|---|
| 05 | [`05_function`](05_function/Readme.md) | Parameters, `*args` / `**kwargs`, lambda, recursion |
| 06 | [`06_Scope`](06_Scope/Readme.md) | The LEGB rule, `global`, closures |
| 07 | [`07_oops`](07_oops/Readme.md) | Classes, inheritance, encapsulation, polymorphism |
| 08 | [`08_decorators`](08_decorators/Readme.md) | Wrapping functions: timer, debugger, cache |

### 🏗️ Stage 3: Real-World Apps

| # | Folder | What you'll learn |
|---|---|---|
| 09 | [`09_error_handling`](09_error_handling/Readme.md) | `try` / `except` / `finally`, files, a JSON-backed YouTube Manager |
| 10 | [`10_database_sqlite`](10_database_sqlite/Readme.md) | SQLite, CRUD, protecting against SQL injection |
| 11 | [`11_handling_apis`](11_handling_apis/Readme.md) | `requests`, JSON responses, robust network calls |
| 12 | [`12_DB`](12_DB/Readme.md) | PostgreSQL in Docker (plus Docker interview notes) |

### 🚀 Stage 4: Pythonic & Advanced

| # | Folder | What you'll learn |
|---|---|---|
| 13 | [`13_Comprehension`](13_Comprehension/Readme.md) | List, set, dict and generator comprehensions |
| 14 | [`14_Generators`](14_Generators/Readme.md) | `yield`, infinite generators, `send()`, `yield from` |
| 15 | [`15_threads_concurrency`](15_threads_concurrency/Readme.md) | Threads vs processes, the GIL, locks, queues |
| 16 | [`16_aysnc_python`](16_aysnc_python/Readme.md) | `asyncio`, mixing in threads and processes, daemons, race conditions, deadlocks |
| 17 | [`17_pydantic`](17_pydantic/Readme.md) | Data validation: models, `Field`, validators, nested models, serialization |

### 🤖 Stage 5: Generative AI

| # | Folder | What you'll learn |
|---|---|---|
| 18 | [`18_Generative_foundation`](18_Generative_foundation/Readme.md) | How LLMs work: tokens, embeddings, attention, the Transformer |
| 19 | [`19_API_Setup_Intergration`](19_API_Setup_Intergration/Readme.md) | API keys, `.env`, message roles, first calls to OpenAI and Gemini |
| 20 | [`20_Prompting`](20_Prompting/Readme.md) | Zero-shot, few-shot, chain-of-thought and persona prompting |
| 21 | [`21_Prompt_Serialization_Instruction`](21_Prompt_Serialization_Instruction/Readme.md) | Chat templates: Alpaca, ChatML, `[INST]`, and why they matter |
| 22 | [`22_Local_LLM_Deployment`](22_Local_LLM_Deployment/Readme.md) | Run models locally with Ollama, serve them with FastAPI |
| 23 | [`23_Hugging_face`](23_Hugging_face/Readme.md) | The Hub, `transformers`, pipelines, asking questions about images |
| 24 | [`24_Agentic_AI_Development`](24_Agentic_AI_Development/Readme.md) | Agents from scratch: tools, the think-act-observe loop, structured output |
| 25 | [`25_RAG_AI_Agent`](25_RAG_AI_Agent/Readme.md) | Chat with a PDF: chunking, embeddings, Qdrant vector search |
| 26 | [`26_Scalable_RAG_Using_Async`](26_Scalable_RAG_Using_Async/Readme.md) | Serve many users with job queues: FastAPI, RQ and Valkey |
| 27 | [`27_multi_model_agent`](27_multi_model_agent/Readme.md) | Send images to an LLM, multimodal vs multi-model systems |
| 28 | [`28_Agentic_Workflow`](28_Agentic_Workflow/Readme.md) | LangGraph: state, nodes, edges, retries and memory |

### 🌐 Stage 6: Backend APIs

| # | Folder | What you'll learn |
|---|---|---|
| 29 | [`29_FastAPI`](29_FastAPI/issue_tracker/Readme.md) | Build a REST API: routes, CRUD, validation, status codes, middleware |

---

## 🧭 How Topics Connect

```
basics ─► conditionals ─► loops ─► iteration ─┬─► comprehensions
                                              └─► generators
functions ─► scope (closures) ─► decorators
OOP ─► @property / @staticmethod (decorators in action)
files + errors ─► SQLite ─► PostgreSQL
APIs ─► threads ─► async
OOP + type hints ─► Pydantic (validating API / JSON data)
tokens ─► embeddings ─► attention ─► Transformer (how LLMs work)
API calls ─► prompting ─► chat templates ─► local LLMs (Ollama + FastAPI)
local LLMs ─► Hugging Face ─► multimodal (images + text)
embeddings ─► RAG ─► scalable RAG (queues + workers)
Pydantic + prompting ─► agents ─► agentic workflows (LangGraph)
```

---

## ▶️ Running the Code

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests aiohttp pydantic

python 01_basics/hello_chai.py
```

Folder 12 needs **Docker**: `cd 12_DB && docker compose up -d`.
Folders 25 and 26 need Docker too; see their Readmes.

---

> ☕ *Learn a little every day, the way you'd sip chai: slowly, often, and with joy.*

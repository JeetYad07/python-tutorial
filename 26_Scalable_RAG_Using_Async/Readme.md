# 🚦 Scalable RAG with Queues: Serve Many Users Without Making Them Wait

> **The idea in one line:** instead of making every user wait while the AI thinks, the server hands back a **token number** straight away, and a **background worker** prepares the answer.

In topic 25 you built a RAG chatbot that answers questions from a PDF, one person at a time in a terminal. Here you turn it into an **API that stays quick even when many people ask at once**.

---

## 📂 What's in This Folder

| File | What it does | At the chai stall ☕ |
|---|---|---|
| [`main.py`](main.py) | Starts the web server on port 8080 | Opens the stall |
| [`server.py`](server.py) | The API: `/chat` and `/job-status` | The cashier |
| [`client/rq_client.py`](client/rq_client.py) | Connects to Valkey and creates the queue | The rail where order slips hang |
| [`queues/worker.py`](queues/worker.py) | `process_query`: the actual RAG work | The chai maker's recipe |
| [`docker-compose.yaml`](docker-compose.yaml) | Runs Valkey, which stores the queue | The wall the rail is fixed to |

---

## ☕ The Story: Two Chai Stalls

**Stall A has one person doing everything.** They take your order, boil the chai, serve it, and only then look at the next customer. Ten customers means the last one waits for nine chais.

**Stall B splits the work.** The cashier takes your order, gives you **token #42**, and turns to the next customer. The slip goes on a rail. Chai makers behind the counter pick up slips one by one. You check the board to see if #42 is ready.

The chai doesn't boil any faster at Stall B. But **nobody is stuck at the counter**, and when it gets busy you just **add another chai maker**.

| Chai stall | This project |
|---|---|
| Customer | User calling the API |
| Cashier | FastAPI server |
| Order slip | Job |
| Token number | `job_id` |
| Slip rail | Queue (RQ, stored in Valkey) |
| Chai maker | `rq worker` |
| Recipe book | Qdrant (searchable PDF chunks) |
| "Is #42 ready?" | `GET /job-status` |

---

# 🌱 Part 1: The Basics

## 1️⃣ RAG in 30 Seconds

**RAG (Retrieval-Augmented Generation)** is an **open-book exam** for an LLM. Rather than answering from memory, it first looks up the right pages, then answers from them.

1. **Retrieve:** find the PDF chunks closest in meaning to the question.
2. **Augment:** paste those chunks into the prompt.
3. **Generate:** the LLM answers using them.

## 2️⃣ Why Plain RAG Struggles with Many Users

Each question needs an embedding call, a vector search and an LLM call. That can take several seconds, and nearly all of it is waiting. If the web request stays open that whole time:

- users stare at a spinner, and slow requests may **time out**
- a burst of users ties up the server
- if the server restarts midway, the **question is lost**

## 3️⃣ What Is a Queue?

A line where the first to arrive is the first served: **FIFO (First In, First Out)**.

```
enqueue ➜  [ job 4 | job 3 | job 2 | job 1 ]  ➜  worker takes job 1 first
```

Three pieces work together:

| Piece | Role |
|---|---|
| **Producer** | Adds jobs (`server.py`) |
| **Broker** | Stores jobs safely in between (Valkey) |
| **Consumer** | Takes jobs and does the work (`rq worker`) |

> 💡 **Redis, Valkey, RQ: who is who?** **Redis** is a very fast in-memory data store. **Valkey** is an open-source fork that speaks the same language, so Python's `redis` package works with it. **RQ (Redis Queue)** is the Python library that builds a job queue on top.

---

# 🔧 Part 2: How This Project Works

## 4️⃣ The Big Picture

```mermaid
sequenceDiagram
    participant U as 🧑 User
    participant API as ⚡ FastAPI
    participant V as 📋 Valkey queue
    participant W as 👷 RQ worker
    participant Q as 📚 Qdrant
    participant AI as 🤖 OpenAI
    U->>API: POST /chat?query=...
    API->>V: enqueue(process_query, query)
    API-->>U: job_id (straight away)
    W->>V: take the next job
    W->>Q: find matching chunks
    W->>AI: question + chunks
    AI-->>W: answer
    W->>V: save the result
    U->>API: GET /job-status?job_id=...
    API->>V: read the result
    API-->>U: answer
```

The API and the worker **never talk directly**. They only share the queue, so either one can restart or scale without the other.

## 5️⃣ The Code, Step by Step

**Step 1: connect to the queue** (`client/rq_client.py`)

```python
from redis import Redis
from rq import Queue

queue = Queue(connection=Redis(host="localhost", port=6379))
```

**Step 2: take the order** (`server.py`)

```python
@app.post('/chat')
def chat(query: str = Query(..., description="The chat query of user")):
    job = queue.enqueue(process_query, query)
    return {"status": "queued", "job_id": job.id}
```

> ⚠️ **It's `enqueue(process_query, query)`, not `enqueue(process_query(query))`.** The first writes a slip for someone else. The second makes the chai yourself at the counter, which defeats the whole point.

**Step 3: do the work** (`queues/worker.py`, shortened)

```python
def process_query(query: str):
    search_results = vector_db.similarity_search(query=query)   # retrieve
    context = "..."                                             # join the chunks
    SYSTEM_PROMPT = f"""...context: {context}"""                # augment (note the f!)
    response = client.chat.completions.create(...)              # generate
    return response.choices[0].message.content                  # RQ saves this
```

**Step 4: collect the answer** (`server.py`)

```python
job = queue.fetch_job(job_id)
return {"result": job.return_value()}   # None until the job has finished
```

---

## ▶️ Run It

**Before you start:** Docker is running, and `OPENAI_API_KEY` is in `.env`. Run every command from the **repo root**.

**One-time setup: index the PDF** (uses OpenAI credits)

```bash
source .venv/bin/activate
docker compose -f 25_RAG_AI_Agent/docker-compose.yaml up -d    # Qdrant
python 25_RAG_AI_Agent/index.py
```

**Terminal 1: start the queue**

```bash
docker compose -f 26_Scalable_RAG_Using_Async/docker-compose.yaml up -d
```

**Terminal 2: start the worker**

```bash
source .venv/bin/activate
OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES rq worker    # the prefix is only needed on macOS
```

**Terminal 3: start the API**

```bash
source .venv/bin/activate
python -m 26_Scalable_RAG_Using_Async.main
```

**Try it** at **http://localhost:8080/docs**, or from a terminal:

```bash
curl -X POST "http://localhost:8080/chat?query=What%20is%20replication"
# {"status":"queued","job_id":"..."}

curl "http://localhost:8080/job-status?job_id=PASTE_THE_ID"
# {"result": null}  means not finished (or failed); try again shortly
```

---

# 🚀 Part 3: Going Further

## 6️⃣ The Life of a Job

```mermaid
stateDiagram-v2
    [*] --> queued: enqueue()
    queued --> started: a worker takes it
    started --> finished: success
    started --> failed: error, crash or timeout
    failed --> queued: retry or requeue
    finished --> [*]
```

`null` alone can't tell "still cooking" from "burnt". A friendlier endpoint reports the status too:

```python
from fastapi import HTTPException

@app.get('/job-status')
def get_result(job_id: str = Query(..., description="Job ID")):
    job = queue.fetch_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found or expired")
    return {"status": job.get_status(), "result": job.return_value()}
```

> ⏳ RQ keeps results for **500 seconds** by default, then deletes them, like a stall clearing uncollected cups. Pass `result_ttl=3600` to `enqueue` to keep them for an hour.

## 7️⃣ Scaling: Add More Chai Makers

One normal RQ worker handles **one job at a time**. More workers means more jobs side by side:

```bash
rq worker-pool -n 4      # on macOS, add the same OBJC_... prefix
```

If each answer takes about 5 seconds, 20 waiting questions need roughly:

| Workers | Time to clear the line |
|---|---|
| 1 | 20 rounds × 5 = 100 s |
| 4 | 5 rounds × 5 = 25 s |
| 10 | 2 rounds × 5 = 10 s |

This is **horizontal scaling**: more workers, not a bigger machine. It has limits. Ten chai makers sharing one stove still queue for the stove, and here the stove is your **OpenAI rate limit**.

## 8️⃣ When Things Go Wrong: Retries and Timeouts

```python
from rq import Retry

queue.enqueue(
    process_query, query,
    retry=Retry(max=3, interval=[10, 30, 60]),   # wait longer after each failure
    job_timeout=120,                             # stop a stuck job after 2 minutes
)
```

Retries with an `interval` need a worker started with `rq worker --with-scheduler`.

> 🔁 **Retried jobs should be idempotent**, meaning running twice does no extra harm. Answering a question twice is fine (it just costs more). Charging a card twice is not.

## 9️⃣ Queue vs `async`: Aren't They the Same?

Both avoid pointless waiting, but in different places.

| | `async` / `await` (topic 16) | Job queue (this topic) |
|---|---|---|
| ☕ Analogy | One person juggling many kettles | Handing slips to other people |
| Runs in | The same process | Separate worker processes |
| If the API restarts | Work in progress is lost | Queued jobs are still in Valkey |
| Best for | Many short waits | Slow or heavy work, retries |

This project is asynchronous in the **system design** sense: the reply comes later. The endpoints themselves are ordinary `def` functions.

## 🔟 Towards Production

- **Keep the API light.** `server.py` imports `worker.py`, so the API also connects to Qdrant and OpenAI on startup. Passing the function's path as a string, `queue.enqueue("26_Scalable_RAG_Using_Async.queues.worker.process_query", query)`, avoids that.
- **Separate queues** by urgency. `rq worker high default` always takes jobs from `high` first.
- **Save the queue to disk** with a Docker volume, or recreating the container can lose waiting jobs.
- **Push instead of poll.** WebSockets or webhooks can announce "#42 is ready!" so users needn't keep asking.
- **Cache** repeated questions to save time and money.
- **Protect it.** Add login and rate limits, and never expose Valkey to the internet.

---

## 🧰 RQ Cheat Sheet

| Command | What it does |
|---|---|
| `rq worker` | Start one worker on the `default` queue |
| `rq worker --burst` | Finish the waiting jobs, then exit |
| `rq worker-pool -n 4` | Start four workers |
| `rq info` | Show queues, workers and job counts |
| `rq requeue --all --queue default` | Try all failed jobs again |

---

## ⚠️ Common Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| `Work-horse terminated unexpectedly ... signal 6` | macOS stops the worker's forked child process | Start it with `OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES` in front |
| `NameError: name 'Redis' is not defined` | `Redis` isn't part of `rq` | `from redis import Redis` |
| Answer ignores the PDF | Prompt is missing its `f`, so the model sees the text `{context}` | `SYSTEM_PROMPT = f"""..."""` |
| Job stays `queued` | No worker is running | Start `rq worker` in another terminal |
| `ModuleNotFoundError` in the worker | Started from the wrong folder | Start it from the repo root |
| `attempted relative import` error | Ran `python main.py` directly | `python -m 26_Scalable_RAG_Using_Async.main` |
| Connection refused on 6379 / 6333 | Valkey / Qdrant isn't running | Start it with `docker compose up -d` |
| Code changes have no effect | The API is still running the old code | Restart the API (and the worker, to be safe) |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Job** | One piece of work waiting to be done |
| **Enqueue / dequeue** | Join the line / leave the line |
| **Broker** | The place jobs are stored between producer and worker |
| **Worker** | A program that takes jobs and runs them |
| **Polling** | Asking "is it ready?" again and again |
| **Fork** | A process making a copy of itself; RQ does this for each job |
| **TTL** | "Time to live": how long something is kept |
| **Idempotent** | Safe to run more than once |
| **Horizontal scaling** | Adding more workers rather than a bigger machine |

---

## 🧪 Try It Yourself

1. 🌱 Stop the worker and send three questions. Check `rq info`, then start the worker and watch the line clear.
2. 🔧 Upgrade `/job-status` to return the job's status as well.
3. 🔧 Send five questions with one worker, then with four. Time both.
4. 🚀 Stop Qdrant, send a question, and see it fail. Start Qdrant and requeue it.

---

## 🎯 Key Takeaways

1. **Don't make users wait at the counter.** Return a `job_id` now and the answer later.
2. A queue doesn't make one answer faster. It keeps the **whole system responsive** under load.
3. **Producer → broker → consumer**: FastAPI adds jobs, Valkey stores them, RQ workers run them.
4. Need more capacity? **Add workers**, until you hit another limit such as the API rate limit.
5. Jobs will fail sometimes, so plan **statuses, timeouts and retries**.

⬅️ **Previous:** [25_RAG_AI_Agent](../25_RAG_AI_Agent/Readme.md) | ➡️ **Next:** [27_multi_model_agent](../27_multi_model_agent/Readme.md)

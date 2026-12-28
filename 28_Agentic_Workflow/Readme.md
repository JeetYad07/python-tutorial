# 🕸️ Agentic Workflows with LangGraph: Draw the Map, Let the AI Travel It

> **The idea in one line:** LangGraph lets you build an AI app as a **flowchart**: boxes do the work, arrows decide what comes next, and a shared notebook remembers everything.

In topic 24 your agent was one big `while True` loop full of `if`s. That's fine for a small agent. As it grows, a flowchart is much easier to read, change and fix.

---

## 📂 What's in This Folder

| File | What it does |
|---|---|
| [`main.py`](main.py) | A first graph with two nodes |
| 🎨 `langraph.excalidraw` | Sketch of a planning → search → check workflow (open at excalidraw.com) |

---

## ☕ The Analogy: An Order Slip Moving Through a Kitchen

An order slip travels from station to station. Each one reads it, does its job, **adds a note**, and passes it on. At the end, a taster decides: serve it, or send it back?

| Kitchen | LangGraph |
|---|---|
| The order slip | **State**: shared data |
| A station | **Node**: a Python function |
| "Then pass it to..." | **Edge** |
| The taster: "serve or redo?" | **Conditional edge** |
| Order arrives / leaves | `START` / `END` |

---

# 🌱 Part 1: The Basics

## 1️⃣ State: the Shared Slip

```python
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]
```

By default, a new value **replaces** the old one. `add_messages` changes that to **add to the list**. It's the difference between rubbing out the slip and writing on the next line. A function like this is called a **reducer**.

## 2️⃣ Nodes: the Workers

A node takes the state and returns **only what changed**, as a dictionary:

```python
def chatbot(state: State):
    return {"messages": ["Hi, this is a message from the chatbot node"]}
```

## 3️⃣ Edges: the Arrows

```python
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", "samplenode")
builder.add_edge("samplenode", END)
```

---

# 🔧 Part 2: How This Project Works

## 4️⃣ The Complete First Graph

```mermaid
flowchart LR
    S((START)) --> C["chatbot"] --> N["samplenode"] --> E((END))
```

```python
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot(state: State):
    return {"messages": ["Hi, this is a message from the chatbot node"]}

def samplenode(state: State):
    return {"messages": ["Sample node message"]}

builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_node("samplenode", samplenode)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", "samplenode")
builder.add_edge("samplenode", END)
graph = builder.compile()

result = graph.invoke({"messages": ["Hi, my name is Jeet"]})
for m in result["messages"]:
    print(m.type, ":", m.content)
```

Watch the slip fill up:

| After | `messages` holds |
|---|---|
| START | Hi, my name is Jeet |
| `chatbot` | + Hi, this is a message from the chatbot node |
| `samplenode` | + Sample node message |

> 💡 All three print as `human`, because LangGraph treats plain strings as user messages. To mark one as the AI's, return `{"messages": [("ai", "Hi!")]}`.

## 🐛 Fix These in `main.py` First

As written, `main.py` stops with `InvalidUpdateError: Expected dict`. Two small typos cause the trouble:

| In `main.py` | Problem | Correct |
|---|---|---|
| `message=Annotated[list, add_messages]` | `=` assigns a value; a field needs `:`. It should also be `messages`, with an **s** | `messages: Annotated[list, add_messages]` |
| `{"messages:[Hi, ...]"}` (in both nodes) | The quotes wrap everything, making a **set** with one string, not a dictionary | `{"messages": ["Hi, ..."]}` |

## ▶️ Run It

From the repo root. No API key needed, because there's no LLM call yet:

```bash
source .venv/bin/activate
python 28_Agentic_Workflow/main.py
```

---

# 🚀 Part 3: Going Further

## 5️⃣ Put a Real LLM in a Node

A node is just a function, so it can call anything:

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o")        # needs OPENAI_API_KEY

def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}
```

## 6️⃣ Conditional Edges: Decide and Retry

Now the taster. A function looks at the state and **returns the name of the next route**:

```mermaid
flowchart LR
    S((START)) --> W["write_answer"]
    W --> Q{"Good enough?"}
    Q -- "retry" --> W
    Q -- "done" --> E((END))
```

```python
class State(TypedDict):
    question: str
    answer: str
    attempts: int

def write_answer(state: State):
    attempts = state["attempts"] + 1
    return {"answer": f"Draft {attempts}", "attempts": attempts}

def is_good(state: State):
    good = state["answer"] == "Draft 2"          # a real app would ask an LLM here
    if good or state["attempts"] >= 3:
        return "done"
    return "retry"

builder = StateGraph(State)
builder.add_node("write_answer", write_answer)
builder.add_edge(START, "write_answer")
builder.add_conditional_edges("write_answer", is_good, {"retry": "write_answer", "done": END})
graph = builder.compile()

print(graph.invoke({"question": "What is RAG?", "answer": "", "attempts": 0}))
# {'question': 'What is RAG?', 'answer': 'Draft 2', 'attempts': 2}
```

> ⚠️ **Always limit retries.** That's the job of `attempts >= 3`. A fussy taster could otherwise send the chai back forever, and you pay for every cup.

## 7️⃣ The Workflow from the Sketch

```mermaid
flowchart TB
    U["🧑 User question"] --> P["🗺️ Planning"]
    P --> D{"Need to search?"}
    D -- "yes" --> W["🔍 Web search"] --> L["🧠 LLM writes the answer"]
    D -- "no" --> L
    L --> G{"🧐 Second LLM:<br/>is it good?"}
    G -- "no, retry" --> P
    G -- "yes" --> E["✅ Final answer"]
```

Every box is a node and every diamond a conditional edge. Using a **different model as the checker** is like asking a friend to proofread: they may catch what you missed.

## 8️⃣ Memory Between Conversations

Each `invoke` normally starts with a blank slip. A **checkpointer** saves the state after each step, like a save point in a game:

```python
from langgraph.checkpoint.memory import InMemorySaver

graph = builder.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "jeet-1"}}

graph.invoke({"messages": ["My name is Jeet"]}, config)
graph.invoke({"messages": ["What is my name?"]}, config)   # sees the first message
```

This uses the `messages` graph from section 4. Same `thread_id`, same conversation. `InMemorySaver` forgets everything when the program stops, so real apps use a database version.

Checkpoints also make **human approval** possible: pause the graph, wait for a person's yes, then continue.

## 9️⃣ Workflow or Agent?

| | Workflow | Agent |
|---|---|---|
| Who chooses the path? | You draw it | The LLM decides as it goes |
| Analogy | A train on tracks | A taxi driver finding a route |
| Predictable? | More | Less |
| Best for | Known steps | Open-ended goals |

You can mix them: fixed tracks with a few smart junctions. **That's an agentic workflow**, and often the sweet spot.

### 🧩 Common patterns

| Pattern | Idea |
|---|---|
| **Chain** | Step 1 → step 2 → step 3 |
| **Router** | Choose one path by question type |
| **Parallel** | Do independent jobs together, then combine |
| **Check and improve** | Write, review, rewrite |
| **Orchestrator and workers** | One plans, others do the parts |

**Do I need LangGraph?** For one LLM call or a small loop, plain Python is simpler. It earns its place with branches, retries, saved state or human approval.

---

## ⚠️ Common Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| `InvalidUpdateError: Expected dict` | A node didn't return a dictionary | `return {"messages": [...]}` |
| Old messages disappear | No reducer | `Annotated[list, add_messages]` |
| `KeyError` when reading state | Key never set, or misspelled | Pass it to `invoke`, check the name |
| Recursion limit error | The loop never reaches `END` | Add a retry limit |
| Graph has no memory | No checkpointer, or a new `thread_id` | Add one and reuse the same ID |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Graph** | Boxes joined by arrows |
| **State** | Data shared by all the nodes |
| **Node** | A function that does one job |
| **Edge** | An arrow to the next node |
| **Conditional edge** | An arrow chosen while running |
| **Reducer** | The rule for merging old and new values |
| **Compile** | Turn the drawing into something runnable |
| **Checkpointer** | Saves state so you can resume |
| **Thread** | One saved conversation |

---

## 🧪 Try It Yourself

1. 🌱 Fix `main.py`, then add a third node called `goodbye`.
2. 🔧 Remove `add_messages` from the state. What happens to the old messages?
3. 🔧 Put a real LLM in the `chatbot` node.
4. 🚀 Build the sketch: plan → maybe search → answer → check, with at most 3 tries.

---

## 🎯 Key Takeaways

1. **State** is the slip, **nodes** are the stations, **edges** are the arrows.
2. Nodes return a **dictionary of changes**, and **reducers** decide how to merge them.
3. **Conditional edges** add decisions and retries. Always set a limit.
4. Draw the parts you know, and let the LLM decide only where it helps.

⬅️ **Previous:** [27_multi_model_agent](../27_multi_model_agent/Readme.md)

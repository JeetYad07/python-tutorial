# 🤖 Agentic AI: Give the LLM Hands, Not Just a Mouth

> **The idea in one line:** a chatbot can only **talk**. An agent can **think, use tools, look at the result, and keep going** until the job is done.

Ask a plain LLM for today's weather in Goa and it says it can't check. In this topic you give it a weather tool, and then it can.

---

## 📂 What's in This Folder

Read the code in this order. Each file adds one idea:

| # | File | What's new |
|---|---|---|
| 1 | [`weather_agent/main.py`](weather_agent/main.py) | A plain LLM call: **can't** get live weather |
| 2 | [`weather_agent/agent.py`](weather_agent/agent.py) | Adds a **tool** and a **loop**: a real agent |
| 3 | [`weather_agent/structured_output.py`](weather_agent/structured_output.py) | Adds **Pydantic** so replies have a fixed shape |
| 4 | [`weather_agent/coding_agent.py`](weather_agent/coding_agent.py) | Adds a tool that **runs terminal commands** ⚠️ |
| 🎨 | `agent_vs_traditional.excalidraw` | Diagrams (open at excalidraw.com) |

---

## ☕ The Analogy: Vending Machine vs Chai Shop Helper

**A vending machine** (traditional software) has fixed buttons. Press B4, get chai. Ask for "something for my sore throat" and nothing happens.

**A helper** (an agent) understands the goal. They think "ginger would help", check the shelf, find it's empty, buy some, and bring you ginger chai. Nobody wrote those steps down.

| The helper | An agent |
|---|---|
| Brain | **LLM**: decides what to do next |
| Hands | **Tools**: normal Python functions |
| Notepad | **Memory**: `message_history` |
| "Keep going until it's done" | **Loop**: `while True` |

> **Agent = LLM + Tools + Memory + Loop**

---

# 🌱 Part 1: The Basics

## 1️⃣ Traditional Software vs Agent

| | Traditional | Agent |
|---|---|---|
| Who picks the steps? | The developer, in advance | The LLM, while running |
| Input | Buttons and forms | A goal in plain language |
| Unexpected case | An error | Can try another way |
| Same input twice | Same steps | Steps may vary |
| Speed and cost | Fast, cheap | Slower, pays per LLM call |
| Great for | Login, payments | Research, support, coding help |

## 2️⃣ The Agent Loop

```mermaid
flowchart LR
    G["🎯 Goal"] --> T["🧠 THINK<br/>pick the next step"]
    T --> A["🛠️ ACT<br/>call a tool"]
    A --> O["👀 OBSERVE<br/>read the result"]
    O --> T
    T -- "goal reached" --> F["✅ Final answer"]
```

## 3️⃣ The Big Secret: the LLM Never Runs Your Tool

The LLM only writes a **request**, such as "please call `get_weather` with Goa". **Your Python code** reads it, runs the function and reports back.

It's a customer writing an order slip. They don't walk into the kitchen. That means **you stay in control** of what actually happens.

---

# 🔧 Part 2: How This Project Works

## 4️⃣ Step 1: Write a Tool

A tool is just a function, plus a dictionary so your code can find it by name:

```python
def get_weather(city: str):
    response = requests.get(f"https://wttr.in/{city}?format=%C+%t", timeout=10)
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    return "Something went wrong"

available_tool = {"get_weather": get_weather}
```

## 5️⃣ Step 2: Tell the LLM the Rules

The system prompt lists the tools and asks for **one JSON step at a time**:

| Step | Who creates it | Meaning |
|---|---|---|
| `START` | User | The question |
| `PLAN` | LLM | A thinking step (can repeat) |
| `TOOL` | LLM | "Please run this tool" |
| `OBSERVE` | **Your code** | The tool's result |
| `OUTPUT` | LLM | Final answer |

## 6️⃣ Step 3: Run the Loop

```python
while True:
    # 1. ask the LLM for the next step, and remember its reply
    # 2. PLAN   → print it, go round again
    # 3. TOOL   → run the function, add an OBSERVE message, go round again
    # 4. OUTPUT → print the answer and break
```

A real run looks like this:

```
> What's the weather in Goa?
PLAN    → The user wants the weather in Goa
PLAN    → I have a get_weather tool for this
TOOL    → get_weather("Goa")
OBSERVE → "The weather in Goa is Smoky haze +23°C"
OUTPUT  → It's hazy and 23°C in Goa right now
```

LLMs have no memory between calls. The agent "remembers" only because you resend `message_history` each time.

## 7️⃣ Structured Output: No More Messy Replies

`agent.py` asks for JSON and hopes the fields are right. `structured_output.py` hands OpenAI a **Pydantic model** (topic 17), so the reply must fit it. It's a printed order form rather than a scribbled note.

```python
class MyOutPutFormat(BaseModel):
    step: str = Field(..., description="PLAN, TOOL or OUTPUT")
    content: Optional[str] = Field(None, description="Text for this step")
    tool: Optional[str] = Field(None, description="Tool name")
    input: Optional[str] = Field(None, description="Input for the tool")

response = client.chat.completions.parse(
    model="gpt-4o", response_format=MyOutPutFormat, messages=message_history
)
step = response.choices[0].message.parsed      # a real Python object
```

The shape is guaranteed. The **content can still be wrong**.

---

## 🐛 Fix These in the Code First

| File | Problem | Fix |
|---|---|---|
| All four | The URL contains `%7Bcity%7D`, which is just the text `{city}` in encoded form. **Your city is never used**, so the weather is for the wrong place | `f"https://wttr.in/{city}?format=%C+%t"` |
| `structured_output.py`, `coding_agent.py` | `tool_input = parsed_res.tool` passes the tool's **name** as its input | `tool_input = parsed_res.input` |
| Same two files | A **comma after each `Field(...)`** turns the default into a tuple, so required fields aren't required | Remove the trailing commas |

---

## ▶️ Run It

You need `OPENAI_API_KEY` in `.env`. From the repo root:

```bash
source .venv/bin/activate
python 24_Agentic_AI_Development/weather_agent/main.py     # can't check the weather
python 24_Agentic_AI_Development/weather_agent/agent.py    # can!
```

Press `Ctrl+C` to stop the agent.

---

# 🚀 Part 3: Going Further

## 8️⃣ The Coding Agent: Powerful and Risky

```python
def run_command(cmd: str):
    return os.system(cmd)
```

With this one tool the agent can create files, run programs and build small apps. It can also **delete your files**.

> 🚨 **You've handed a stranger the shop keys.** The LLM might misunderstand, or text it reads might trick it. That trick is called **prompt injection**.

A safer version asks first, has a time limit, and returns what the command printed. (`os.system` returns only an exit code, so the agent can't see the output.)

```python
import subprocess

def run_command(cmd: str):
    if input(f"Run `{cmd}`? (y/n) ").strip().lower() != "y":
        return "The user refused this command"
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        return "The command took too long and was stopped"
    return result.stdout + result.stderr
```

For real use, also run it inside a **sandbox** such as a Docker container.

## 9️⃣ Native Tool Calling

You built the loop by hand, which is the best way to understand it. LLM APIs also have it **built in**: you describe the tools in a `tools` list and the model returns proper tool calls.

| | By hand (this folder) | Native tool calling |
|---|---|---|
| Tool descriptions | In the prompt | In the `tools` parameter |
| Request format | JSON you invented | Standard format |
| Best for | Learning | Real projects |

## 🔟 Making Agents Reliable

- **Limit the loop.** Use `for _ in range(10)` rather than `while True`, or a confused agent can spend money forever.
- **Return errors as text**, so the agent can react instead of crashing.
- **Check the tool name** exists before calling it.
- **Give the fewest tools possible.** Too many choices cause wrong ones.
- **Ask a human** before anything costly or permanent.
- **Log every step.** You can't fix what you can't see.

> 💡 **Don't use an agent when plain code will do.** If you already know the steps, write them. It's faster, cheaper and more predictable.

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Agent** | An LLM that uses tools in a loop to reach a goal |
| **Tool** | A function the LLM can ask your code to run |
| **Observation** | The tool's result, given back to the LLM |
| **ReAct** | "Reason + Act": the think, act, observe pattern |
| **Structured output** | A reply forced into a fixed shape |
| **Prompt injection** | Hidden text that tricks an LLM into bad actions |
| **Sandbox** | A sealed-off place where mistakes can't spread |
| **Human in the loop** | A person approves important steps |

---

## 🧪 Try It Yourself

1. 🌱 Fix the URL, then ask for the weather in two cities at once. Count the tool calls.
2. 🔧 Add a `get_time` tool. Remember to describe it in the prompt.
3. 🔧 Replace the inner `while True` with a 10-step limit.
4. 🚀 Rewrite `agent.py` using native tool calling.

---

## 🎯 Key Takeaways

1. **Agent = LLM + tools + memory + loop.**
2. The LLM **asks**; your code **acts**. That's where you put the safety checks.
3. **Structured output** fixes the shape of a reply, not its truth.
4. More power needs more **limits, approval and logging**.

⬅️ **Previous:** [23_Hugging_face](../23_Hugging_face/Readme.md) | ➡️ **Next:** [25_RAG_AI_Agent](../25_RAG_AI_Agent/Readme.md)

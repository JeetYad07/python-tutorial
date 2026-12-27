# 🎯 Prompting: Getting the Answer You Actually Want

> **The idea in one line:** the model only sees the text you send it, so **how you ask decides what you get.** A prompt is the job description you hand to the model.

Same model, same question, very different answers, depending on the prompt. This topic covers the four classic prompting techniques, each with a working script.

---

## 📂 What's in This Folder

| File | Technique | One-line idea |
|---|---|---|
| [`zero_shot_prompt.py`](zero_shot_prompt.py) | **Zero-shot** | Just give the instruction, no examples |
| [`few_shot.py`](few_shot.py) | **Few-shot** | Show a few examples of input → output first |
| [`chain_of_thought.py`](chain_of_thought.py) | **Chain of thought** | Ask it to work step by step |
| [`persona_prompt.py`](persona_prompt.py) | **Persona** | Make it act as a specific person or character |
| `.env` | | Your API keys (git-ignored) |

---

## 🗺️ Which Technique When?

```mermaid
flowchart TD
    Q{"What do you need?"} --> A["Simple, common task<br/>(translate, summarise)"]
    Q --> B["A strict output format<br/>(JSON, labels)"]
    Q --> C["Maths, logic,<br/>multi-step problems"]
    Q --> D["A voice or character<br/>(chatbot, brand, tutor)"]
    A --> A1["🎯 Zero-shot"]
    B --> B1["📚 Few-shot"]
    C --> C1["🧠 Chain of thought"]
    D --> D1["🎭 Persona"]
```

These are **not** either/or. Real prompts often mix them, for example a persona that thinks step by step and answers in a few-shot JSON format.

---

## 🧱 Anatomy of a Good Prompt

Think of briefing a new employee. A good prompt usually has these parts:

| Part | Question it answers | Example |
|---|---|---|
| **Role** | Who are you? | "You are Procoder, a coding assistant." |
| **Task** | What should you do? | "Write Python code for the user's request." |
| **Rules** | What must you avoid? | "If it isn't about coding, say 'Sorry I can't help.'" |
| **Format** | What should the answer look like? | "Reply only as JSON: `{"code": ..., "isCodingQuestion": ...}`" |
| **Examples** | What does good look like? | Q → A pairs (few-shot) |

```
❌ Weak:   "write code for sum"
✅ Strong: "You are a Python tutor. Write a function that adds two numbers,
           include a docstring, and show one example call. Keep it under 10 lines."
```

---

## 1️⃣ Zero-Shot Prompting: `zero_shot_prompt.py`

**Zero-shot** means **zero examples**. You give an instruction and trust the model to understand.

```python
SYSTEM_PROMPT = "You are a coding agent and your name is Procoder. If user ask anything else other than coding. Just say Sorry I can't help."

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user",   "content": "Can you tell me funny joke"},
]
```

**Expected result:** `Sorry I can't help.` The rule in the system prompt wins over the user's request.

| ✅ Good at | ❌ Weak at |
|---|---|
| Common tasks the model already knows | Strict or unusual formats |
| Quick experiments | Consistent output across many calls |

---

## 2️⃣ Few-Shot Prompting: `few_shot.py`

**Few-shot** means you **show** a few examples before the real question. The model copies the pattern. This is the best way to lock in an output format.

```python
SYSTEM_PROMPT = """
You are a coding agent and your name is Procoder.
If user ask anything else other than coding. Just say Sorry I can't help.

Output Format:
{"code": "string" or null, "isCodingQuestion": bool}

Examples:
Q: Can you explain the a + b whole square?
A: {"code": null, "isCodingQuestion": false}

Q: Hey, write a code in python for adding two numbers.
A: {"code": "def add(a, b):\\n    return a + b", "isCodingQuestion": true}
"""
```

```mermaid
flowchart LR
    E1["Example 1<br/>maths → code: null, false"] --> P(("🤖 learns<br/>the pattern"))
    E2["Example 2<br/>coding → code, true"] --> P
    P --> R["Real question<br/>→ same JSON shape ✅"]
```

### ⚠️ Watch out: examples teach *everything*, including mistakes

The model copies your examples **exactly**, errors included. Three things to check in `few_shot.py`:

| Problem | Why it matters | Fix |
|---|---|---|
| The "adding two numbers" example says `"isCodingQuestion": false` | It **is** a coding question, so the model learns the wrong label | Change it to `true` |
| `{{` and `}}` around the format | Double braces are only needed inside f-strings or `.format()`. In a normal string the model sees literal `{{` | Use single `{ }` |
| The code inside the JSON has real line breaks | That isn't valid JSON, so `json.loads()` would fail | Write the line break as `\n` inside the string |

> 💡 **Tip:** 2–5 varied examples usually work better than 1. Include at least one "edge case" (like the refusal example).

---

## 3️⃣ Chain-of-Thought Prompting: `chain_of_thought.py`

**Chain of thought (CoT)** asks the model to **work through the problem step by step** before giving the final answer. Because an LLM writes one token at a time (topic 18), writing out the steps gives it "room to think", and accuracy on maths and logic goes up.

```python
SYSTEM_PROMPT = """
You are an expert problem-solving assistant.
Solve problems systematically. Break complex questions into smaller steps.

Provide:
1. Understanding
2. Approach
3. Solution
4. Final Answer
5. Verification
"""
```

**What a CoT answer looks like** for *"(a + b)²?"* (illustrative):

```
1. Understanding: We need to expand (a + b)².
2. Approach:      (a + b)² = (a + b)(a + b), then multiply every term.
3. Solution:      a·a + a·b + b·a + b·b = a² + 2ab + b²
4. Final Answer:  (a + b)² = a² + 2ab + b²
5. Verification:  a=1, b=2 → (3)² = 9, and 1 + 4 + 4 = 9 ✅
```

| Without CoT | With CoT |
|---|---|
| Jumps straight to an answer | Shows working, catches its own mistakes |
| Faster, fewer tokens | Slower, more tokens (costs more) |
| Fine for simple facts | Better for maths, logic, planning |

> 💡 Modern **reasoning models** do this thinking internally. For them, a simple clear question is often enough.

---

## 4️⃣ Persona Prompting: `persona_prompt.py`

A **persona** prompt gives the model a character to play: name, age, interests, tone of voice. It's how chatbots, brand assistants, and "AI clones" are built.

```python
SYSTEM_PROMPT = """
You are an AI Persona of Jeet Yadav, a 28-year-old tech enthusiast who loves
coding and problem solving, hits the gym, makes funny gym content, and freelances.
Works mainly with JS and Python.

Examples:
Q: Hey
A: Hey! What's up. How's it going.
(100-150 examples)
"""
```

**What makes a persona feel real:**

```mermaid
mindmap
  root((🎭 Persona))
    Identity
      Name, age, job
    Interests
      Coding, gym, freelancing
    Voice
      Casual, funny, short replies
    Examples
      Real chats in their style
    Boundaries
      What it won't say or do
```

The `(100-150 examples)` note is the real secret: **many real example replies** teach the tone far better than any description.

> ⚠️ Only build a persona of **yourself** or someone who agreed to it, and tell users they're talking to an AI.

---

## 🆚 All Four Side by Side

| Technique | Examples needed | Best for | Cost |
|---|---|---|---|
| 🎯 Zero-shot | 0 | Quick, common tasks | 💲 lowest |
| 📚 Few-shot | 2–5+ | Fixed formats, labels, JSON | 💲💲 |
| 🧠 Chain of thought | 0 (or a worked example) | Maths, logic, multi-step | 💲💲💲 longer answers |
| 🎭 Persona | Many, for a good voice | Chatbots, characters | 💲💲 |

---

## ✍️ Prompting Golden Rules

1. **Be specific.** "Summarise in 3 bullet points for a 10-year-old" beats "summarise".
2. **Show, don't just tell.** One example is worth ten adjectives.
3. **Fix the format.** Ask for JSON or a template if code will read the answer.
4. **Give it an exit.** Tell it what to say when it can't or shouldn't answer.
5. **Iterate.** Change one thing at a time, rerun, compare.
6. **Put rules in `system`, questions in `user`.**

---

## ▶️ Running the Code

```bash
cd 20_Prompting
source ../.venv/bin/activate
python zero_shot_prompt.py
python few_shot.py
python chain_of_thought.py
python persona_prompt.py
```

These scripts use OpenAI (paid). To practise for free, switch the client to Gemini; see section 5 of [topic 19](../19_API_Setup_Intergration/Readme.md).

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Prompt** | The text you send to the model |
| **Prompt engineering** | The skill of writing prompts that work reliably |
| **Shot** | One example in the prompt ("few-shot" = a few examples) |
| **Chain of thought (CoT)** | Asking for step-by-step working |
| **Persona** | A character the model plays |
| **Hallucination** | A confident answer that is made up; clear prompts and "say I don't know" rules reduce it |
| **Structured output** | Answers in a fixed format such as JSON |

---

## 🎯 Key Takeaways

1. The prompt **is** the program: change the words and you change the behaviour.
2. **Zero-shot** for easy tasks, **few-shot** for formats, **CoT** for reasoning, **persona** for voice.
3. Examples are powerful, so make sure they are **correct**.
4. Mix techniques freely in real projects.

⬅️ **Previous:** [19_API_Setup_Intergration](../19_API_Setup_Intergration/Readme.md) · ➡️ **Next:** [21_Prompt_Serialization_Instruction](../21_Prompt_Serialization_Instruction/Readme.md)

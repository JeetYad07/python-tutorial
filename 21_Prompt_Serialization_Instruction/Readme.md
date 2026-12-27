# 🧾 Prompt Serialization: How Chat Messages Become One Long Text

> **The idea in one line:** an LLM can only read **one long string of tokens**. Your neat list of `system` / `user` / `assistant` messages has to be **flattened ("serialized") into text** with special markers, and every model family uses its own markers.

In topics 19 and 20 you sent messages as Python dictionaries. This topic shows what happens **after** that: the hidden text format the model actually sees. This matters a lot when you run **local models** (topic 22) or **fine-tune** your own.

---

## 📂 What's in This Folder

| File | What it is |
|---|---|
| [`prompt.md`](prompt.md) | Your short notes on the three prompt styles: Alpaca, ChatML, INST |

---

## 🗺️ The Big Picture

```mermaid
flowchart LR
    A["🐍 Python messages<br/>[{role: system, ...},<br/>{role: user, ...}]"] --> B["🧾 Chat template<br/>(serialization)"]
    B --> C["📜 One string<br/>&lt;|im_start|&gt;system ..."]
    C --> D["✂️ Tokenizer<br/>(topic 18)"]
    D --> E(("🤖 Model"))
    E --> F["💬 Reply tokens<br/>until the 'end' marker"]
```

With an API like OpenAI or Gemini, **the server does the serialization for you.** With a raw local model, **you** (or a library such as Ollama or Hugging Face `transformers`) must use the **exact** format the model was trained on.

### 🤔 Why so strict?

A model learns its format during training, the way a person learns the layout of a form. Give it a different layout and it gets confused: it may keep talking as the user, forget the system rules, or never stop.

| Format the model expects | What you send | Result |
|---|---|---|
| ChatML | ChatML | ✅ Clean answer, stops properly |
| ChatML | Alpaca | ❌ Rambles, invents new "### Input:" sections, ignores rules |

---

## 1️⃣ Alpaca Format: Simple Instruction Style

From Stanford's **Alpaca** project (2023). It uses plain Markdown-style headings and was made for **single instructions**, not long chats.

```text
### Instruction:
You are a helpful maths tutor.

### Input:
What is 2 + 2?

### Response:
```

The model continues writing after `### Response:`.

| ✅ Pros | ❌ Cons |
|---|---|
| Very easy for humans to read | No real multi-turn chat support |
| Popular for fine-tuning datasets | No special tokens, so the boundaries are fuzzy |

---

## 2️⃣ ChatML: Chat Markup Language

**ChatML** wraps every message in special tokens: `<|im_start|>` and `<|im_end|>`. OpenAI introduced it; open models such as **Qwen** use it.

```text
<|im_start|>system
You are a helpful maths tutor.<|im_end|>
<|im_start|>user
What is 2 + 2?<|im_end|>
<|im_start|>assistant
```

The prompt **ends on an open assistant turn**, which is the model's cue to write the reply. It stops when it produces `<|im_end|>`.

```mermaid
flowchart TB
    subgraph T1["Turn 1"]
      S["&lt;|im_start|&gt;system<br/>rules&lt;|im_end|&gt;"]
    end
    subgraph T2["Turn 2"]
      U["&lt;|im_start|&gt;user<br/>question&lt;|im_end|&gt;"]
    end
    subgraph T3["Turn 3: model writes here ✍️"]
      A["&lt;|im_start|&gt;assistant<br/>..."]
    end
    T1 --> T2 --> T3
```

> 📝 In your `prompt.md` notes, ChatML is written as JSON (`{"role": ..., "content": ...}`). That JSON is the **API view**. The `<|im_start|>` text above is what the model sees **after** serialization. Both describe the same conversation.

---

## 3️⃣ INST Format: Llama 2 and Mistral

Meta's **Llama 2** and **Mistral** models wrap the user's turn in `[INST] ... [/INST]` ("instruction") tags.

**Llama 2 (with a system prompt):**
```text
<s>[INST] <<SYS>>
You are a helpful maths tutor.
<</SYS>>

What is 2 + 2? [/INST]
```

**Mistral (simplest form):**
```text
<s>[INST] What is 2 + 2? [/INST]
```

| Marker | Meaning |
|---|---|
| `<s>` / `</s>` | Start and end of one exchange |
| `[INST]` / `[/INST]` | The user's instruction begins / ends |
| `<<SYS>>` / `<</SYS>>` | The system prompt (Llama 2 only) |

---

## 4️⃣ Other Formats You Will Meet

| Model family | Markers (simplified) |
|---|---|
| **Llama 3** | `<\|start_header_id\|>user<\|end_header_id\|>` … `<\|eot_id\|>` |
| **Gemma** | `<start_of_turn>user` … `<end_of_turn>` then `<start_of_turn>model` |
| **Qwen** | ChatML (`<\|im_start\|>` / `<\|im_end\|>`) |
| **Phi** | `<\|user\|>` … `<\|end\|>` `<\|assistant\|>` |

You don't need to memorise these. Every model ships with a **chat template**, and the tools apply it for you.

---

## 🧪 Try It Yourself: Serialize One Conversation Three Ways

```python
messages = [
    {"role": "system", "content": "You are a helpful maths tutor."},
    {"role": "user",   "content": "What is 2 + 2?"},
]

def to_alpaca(messages):
    system = next(m["content"] for m in messages if m["role"] == "system")
    user   = next(m["content"] for m in messages if m["role"] == "user")
    return f"### Instruction:\n{system}\n\n### Input:\n{user}\n\n### Response:\n"

def to_chatml(messages):
    text = ""
    for m in messages:
        text += f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    return text + "<|im_start|>assistant\n"      # open turn for the model

def to_llama2(messages):
    system = next(m["content"] for m in messages if m["role"] == "system")
    user   = next(m["content"] for m in messages if m["role"] == "user")
    return f"<s>[INST] <<SYS>>\n{system}\n<</SYS>>\n\n{user} [/INST]"

for name, fn in [("Alpaca", to_alpaca), ("ChatML", to_chatml), ("Llama 2", to_llama2)]:
    print(f"===== {name} =====")
    print(fn(messages))
```

Save it as `serialize.py` and run `python serialize.py`. The output matches the three blocks shown above. (Tested.)

### 🏭 How the professionals do it

In real projects you never hand-write templates. You let the library apply the model's own template:

```python
# Hugging Face transformers
from transformers import AutoTokenizer
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
print(tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True))
```

Ollama (topic 22) does the same automatically: you pass `messages` and it applies the right template.

---

## 🔗 How This Connects to Earlier Topics

| Topic | Connection |
|---|---|
| 18: Tokenization | Markers such as `<\|im_start\|>` are **special tokens** with their own IDs |
| 19: API setup | The `messages` list you send is serialized on the server |
| 20: Prompting | Your system prompt ends up inside the `system` block |
| 22: Local LLMs | You run the model yourself, so the template matters |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Serialization** | Turning structured data (a list of dicts) into one flat string |
| **Chat template** | The model-specific rule for that serialization |
| **Special token** | A reserved token used as a marker, not as a normal word |
| **Instruct model** | A model fine-tuned to follow instructions in a chat format |
| **Base model** | A raw model that only continues text and knows no chat format |
| **Generation prompt** | The open `assistant` turn at the end that tells the model "your turn" |
| **Fine-tuning** | Training a model further on your own examples, in a chosen format |

---

## 🎯 Key Takeaways

1. The model reads **one string**. Roles exist only as **text markers** in it.
2. Each model family has its **own** template (Alpaca, ChatML, INST, Llama 3, Gemma...).
3. Using the wrong template makes the model ramble, ignore rules, or never stop.
4. APIs and tools such as Ollama apply the template for you; it matters most for local models and fine-tuning.

⬅️ **Previous:** [20_Prompting](../20_Prompting/Readme.md) · ➡️ **Next:** [22_Local_LLM_Deployment](../22_Local_LLM_Deployment/Readme.md)

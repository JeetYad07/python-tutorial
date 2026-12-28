# 🤗 Hugging Face: The World's Biggest Shelf of AI Models

> **The idea in one line:** Hugging Face is like **GitHub for AI models**, and its `transformers` library lets you download and run one in a few lines of Python.

In topic 22, Ollama ran models for you behind the scenes. Here you load them **directly in Python**, which opens up far more than chat: images, audio, translation, classification and more.

---

## 📂 What's in This Folder

| File | What it does |
|---|---|
| [`01_basics/main.py`](01_basics/main.py) | Shows a photo to Google's Gemma 3 model and asks "What animal is on the candy?" |

---

## ☕ The Analogy: A Giant Spice Market

You want to make chai but don't grow your own ginger. You go to a **market** where thousands of growers display their goods, each with a **label**.

| Spice market | Hugging Face |
|---|---|
| The market | The **Hub** (huggingface.co) |
| A packet of masala | A **model** |
| The label on the packet | The **model card** (uses, limits, licence) |
| Raw ingredients | **Datasets** |
| Free tasting counters | **Spaces** (demos in the browser) |
| A ready-mix: just add water | `pipeline()` |
| "Members only" packets | **Gated models**: accept the terms first |

---

# 🌱 Part 1: The Basics

## 1️⃣ Your First Pipeline

`pipeline()` is the ready-mix. You name a **task** and a **model**, and it handles the rest.

```python
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
)
print(classifier("This masala chai is wonderful!"))
# a list like [{'label': 'POSITIVE', 'score': 0.99...}]
```

This is a small model and a good first test. The first run downloads it; later runs reuse the copy on disk.

## 2️⃣ What a Pipeline Does Inside

```mermaid
flowchart LR
    A["📝 Your input"] --> B["1. Preprocess<br/>text or image to numbers"]
    B --> C["2. Model<br/>numbers in, numbers out"]
    C --> D["3. Postprocess<br/>numbers to a readable answer"]
    D --> E["✅ Result"]
```

Models only understand numbers. Steps 1 and 3 are the translators on either side.

## 3️⃣ Popular Tasks

| Task name | What it does |
|---|---|
| `text-generation` | Continue text or chat |
| `sentiment-analysis` | Positive or negative? |
| `zero-shot-classification` | Sort text into labels you make up |
| `automatic-speech-recognition` | Speech to text |
| `image-classification` | What is in this picture? |
| `image-text-to-text` | Answer questions about a picture ⬅️ **this folder** |

---

# 🔧 Part 2: How This Project Works

## 4️⃣ Asking Questions About a Picture

```python
from transformers import pipeline

pipe = pipeline("image-text-to-text", model="google/gemma-3-4b-it")

messages = [
    {
        "role": "user",
        "content": [
            {"type": "image", "url": "https://.../candy.JPG"},
            {"type": "text", "text": "What animal is on the candy?"},
        ],
    },
]
result = pipe(text=messages)
print(result)
```

It's the same `messages` idea as topics 19 and 20, except `content` is now a **list** that can mix pictures and text.

> ⚠️ `main.py` calls `pipe(text=messages)` but never prints the result, so you'd see no answer. Store it and `print` it, as above.

### 🏷️ Reading a model name

`google/gemma-3-4b-it`

| Part | Meaning |
|---|---|
| `google` | Who published it |
| `gemma-3` | Model family and version |
| `4b` | About 4 billion parameters |
| `it` | **Instruction-tuned**: trained to follow requests |

## ▶️ Run It

From the repo root. Image pipelines need two extra packages:

```bash
source .venv/bin/activate
pip install pillow torchvision
```

Gemma is **gated**, so you must also:

1. Open the [model page](https://huggingface.co/google/gemma-3-4b-it), log in and accept the licence.
2. Create a **Read** token in your Hugging Face settings.
3. Run `hf auth login` and paste it in. Never put the token in your code.

```bash
python 23_Hugging_face/01_basics/main.py
```

> ⚠️ **Too big for an 8 GB Mac.** 4 billion parameters × 2 bytes is about **8 GB** before macOS gets any memory. Try a much smaller, ungated model instead: `HuggingFaceTB/SmolVLM-256M-Instruct`. Expect simpler answers.

---

# 🚀 Part 3: Going Further

## 5️⃣ Opening the Ready-Mix

A pipeline hides two objects you can use yourself for more control:

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

name = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForSequenceClassification.from_pretrained(name)

inputs = tokenizer("This masala chai is wonderful!", return_tensors="pt")
with torch.no_grad():                         # we're using it, not training it
    logits = model(**inputs).logits           # raw scores
best = logits.argmax(dim=-1).item()
print(model.config.id2label[best])
```

The tokenizer and model must share the **same name**. Mixing them is like reading a Hindi recipe with a French dictionary.

## 6️⃣ Making Models Fit

| Technique | Chai version |
|---|---|
| **Pick a smaller model** | Buy a smaller packet |
| **Quantization** (topic 22) | Same recipe, rounded measurements |
| **Use a GPU** (`device="mps"` on Apple chips) | A bigger flame: faster, but doesn't add memory |
| **Hosted inference** | Order from a bigger kitchen |

## 7️⃣ Fine-Tuning in One Minute

Fine-tuning gives a trained chai maker a few days in **your** kitchen. They already know chai; they just learn your style. **LoRA** makes it cheaper by training small add-on layers and leaving the original model alone.

Try in this order: **better prompt → RAG (topic 25) → fine-tuning.**

## 8️⃣ Which Tool Should I Use?

| | Cloud API | Ollama | Hugging Face |
|---|---|---|---|
| Setup | Easiest | Easy | More steps |
| Choice of tasks | What the provider offers | Mostly chat models | Huge |
| Control | Low | Medium | **Highest** |
| Best for | Top quality fast | Private local chat | Experiments, special tasks, fine-tuning |

---

## ⚠️ Common Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| `401` / `403` or "gated repo" | Terms not accepted or not logged in | Accept on the model page, then `hf auth login` |
| Error mentioning PIL or torchvision | Image packages missing | `pip install pillow torchvision` |
| Mac freezes or process is killed | Model bigger than RAM | Use a smaller model |
| First run is very slow | It's downloading | Wait; it's saved for next time |
| Script ends with no output | Result never printed | `print(pipe(...))` |
| Disk filling up | Old models in the cache | Look in `~/.cache/huggingface` |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Hub** | The website where models and datasets are shared |
| **Transformers** | The Python library that loads and runs models |
| **Pipeline** | A shortcut that joins preprocessing, model and postprocessing |
| **Checkpoint** | A saved copy of a model's learned numbers |
| **Gated model** | One you must request or accept terms for |
| **Multimodal** | Handles more than one kind of input, such as text and images |
| **Logits** | Raw scores before they become an answer |

---

## 🧪 Try It Yourself

1. 🌱 Run the sentiment pipeline on three sentences, one of them sarcastic.
2. 🔧 Use `zero-shot-classification` to sort messages into "order", "complaint" and "praise".
3. 🚀 Swap in SmolVLM and ask about a photo of your own.

---

## 🎯 Key Takeaways

1. The **Hub** stores models; **`transformers`** runs them.
2. **`pipeline(task, model)`** is the quickest way to start.
3. **Check the model card, licence and size** before downloading.
4. When you need more control, use the **tokenizer and model** directly.

⬅️ **Previous:** [22_Local_LLM_Deployment](../22_Local_LLM_Deployment/Readme.md) | ➡️ **Next:** [24_Agentic_AI_Development](../24_Agentic_AI_Development/Readme.md)

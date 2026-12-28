# 🖼️ Multimodal AI: Give the LLM Eyes

> **The idea in one line:** a **multimodal** model understands more than text, so you can send it a **picture and a question together**.

Until now you described things in words. Here you simply show the model a photo and ask for a caption.

---

## 📂 What's in This Folder

| File | What it does |
|---|---|
| [`image/main.py`](image/main.py) | Sends an image URL to OpenAI and prints a caption of about 50 words |

> 📝 **Multi-modal or multi-model?** They sound alike but differ. **Multimodal** is one model with several senses (this folder's code). **Multi-model** is several models working together. Both are covered below.

---

## ☕ The Analogy: Describing a Snack over the Phone

Phone a friend and describe an unknown snack: "round, golden, a bit crispy...". They guess. That's a **text-only** model.

Now **send them a photo**. "Oh, that's a kachori!" That's a **multimodal** model.

| Sense | Modality | Example job |
|---|---|---|
| 📖 Reading | Text | Summarise an email |
| 👀 Seeing | Images | Caption a photo, read a receipt |
| 👂 Hearing | Audio | Transcribe a meeting |
| 🎬 Watching | Video | Describe a clip |

Not every model has every sense. Check its documentation.

---

# 🌱 Part 1: The Basics

## 1️⃣ One Small Change to `messages`

A text-only message has a **string** as its content:

```python
{"role": "user", "content": "Hello"}
```

A multimodal message has a **list of parts**:

```python
{
    "role": "user",
    "content": [
        {"type": "text", "text": "Generate a caption for this image in 50 words"},
        {"type": "image_url", "image_url": {"url": "https://.../photo.jpeg"}},
    ],
}
```

It's an envelope: before, it held one letter. Now it can hold a letter **and** photos.

## 2️⃣ How Can a Language Model See?

```mermaid
flowchart LR
    A["🖼️ Image"] --> B["Cut into<br/>small patches"]
    B --> C["Each patch<br/>becomes numbers"]
    T["📝 Text tokens"] --> D["🧠 Same model<br/>looks at both"]
    C --> D
    D --> E["💬 Text answer"]
```

Text is split into tokens (topic 18). In a typical vision model, an image is split into **patches** in much the same way, like a mosaic. The model then uses attention across both.

---

# 🔧 Part 2: How This Project Works

```python
client = OpenAI()

response = client.chat.completions.create(
    model="...",                 # must be a model that accepts images
    messages=[...],              # text + image, as above
)
print(response.choices[0].message.content)
```

## ▶️ Run It

You need `OPENAI_API_KEY` in `.env`. From the repo root:

```bash
source .venv/bin/activate
python 27_multi_model_agent/image/main.py
```

If you see "model not found", replace the `model` value with an image-capable model your account can use.

## 3️⃣ Using a Photo from Your Computer

OpenAI can't open a path on your laptop. Turn the file into text with **base64** and send that:

```python
import base64

with open("chai.jpg", "rb") as f:
    encoded = base64.b64encode(f.read()).decode()

image_part = {
    "type": "image_url",
    "image_url": {"url": f"data:image/jpeg;base64,{encoded}"},
}
```

For a PNG, use `data:image/png`. Base64 is **not encryption**: anyone can decode it.

---

# 🚀 Part 3: Going Further

## 4️⃣ Comparing Several Images

Add more parts to the list and refer to them by order:

```python
"content": [
    {"type": "text", "text": "What changed between the first and second photo?"},
    {"type": "image_url", "image_url": {"url": before_url}},
    {"type": "image_url", "image_url": {"url": after_url}},
]
```

## 5️⃣ Turning Pictures into Data

Combine vision with **Pydantic** (topics 17 and 24) and a receipt photo becomes a Python object:

```python
class Receipt(BaseModel):
    shop: str
    total: float
    items: list[str]

response = client.chat.completions.parse(
    model="...", messages=messages, response_format=Receipt
)
receipt = response.choices[0].message.parsed
```

Always check important values. A blurry `8` can become a `3`, and it will still look perfectly valid.

## 6️⃣ Controlling Cost

Images use tokens too, and larger ones usually cost more.

| Tip | Why |
|---|---|
| Resize big photos first | Fewer tokens, faster upload |
| Crop to the useful part | Cheaper, and less to distract the model |
| Use `"detail": "low"` inside `image_url` for simple questions | A rough look is often enough |
| Use `"detail": "high"` for small text | It needs a closer look |

## 7️⃣ From Multimodal to Multi-Model

No single model is best at everything. A **multi-model** system is a kitchen with specialists:

```mermaid
flowchart LR
    U["🧑 Request"] --> R{"🧭 Router"}
    R -- "simple question" --> S["⚡ Small, cheap model"]
    R -- "has a photo" --> V["👀 Vision model"]
    R -- "hard problem" --> L["🧠 Large model"]
    S --> A["✅ Answer"]
    V --> A
    L --> A
```

| Pattern | How it works |
|---|---|
| **Router** | Send each request to the best-suited model |
| **Chain** | One model describes the photo, another writes the post |
| **Judge** | One model answers, another checks it |
| **Fallback** | If one is down, use another |

Start with **one** model. Add another only when it fixes a problem you can measure.

## 8️⃣ What Vision Models Get Wrong

- Counting many objects
- Tiny, blurry or rotated text
- Exact positions ("how many pixels from the left?")
- Details that aren't there: they **hallucinate** too

> 🔒 **Privacy:** an image can include faces, addresses or card numbers. Remove what isn't needed before uploading. **Text inside an image** can also carry trick instructions (prompt injection), so treat it as untrusted.

---

## ⚠️ Common Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| "Model not found" | Wrong name or no access | Use a model available to your account |
| Model rejects the image | It's text-only | Pick one that accepts images |
| Can't download the image | URL is private or blocked | Send it as base64 |
| Misses small details | Image too small or low detail | Crop, or use `"detail": "high"` |
| `401` error | API key missing | Check `.env` |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Modality** | A type of data: text, image, audio, video |
| **Multimodal** | One model that handles several types |
| **Multi-model** | A system using several models |
| **VLM** | Vision-language model |
| **Patch** | A small square of an image |
| **Base64** | A way to write a file as plain text |
| **OCR** | Reading text from an image |

---

## 🧪 Try It Yourself

1. 🌱 Ask for a caption in Hindi, then as a movie title.
2. 🔧 Caption a photo from your own computer using base64.
3. 🔧 Turn a receipt into a `Receipt` object and check every value.
4. 🚀 Build a small router: photos go to a vision model, plain text to a cheaper one.

---

## 🎯 Key Takeaways

1. **Multimodal** means one model with several senses.
2. The only code change: `content` becomes a **list of parts**.
3. Use a **URL** for public images and **base64** for local ones.
4. Vision models make mistakes too, so **verify** what matters.

⬅️ **Previous:** [26_Scalable_RAG_Using_Async](../26_Scalable_RAG_Using_Async/Readme.md) | ➡️ **Next:** [28_Agentic_Workflow](../28_Agentic_Workflow/Readme.md)

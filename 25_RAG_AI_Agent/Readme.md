# 📚 RAG: Let the AI Read Your Book Before It Answers

> **The idea in one line:** find the right pages **first**, then let the LLM answer **from those pages** and tell you where it looked.

An LLM hasn't seen your private files and can confidently make things up. RAG fixes that by handing it the relevant text along with your question. Here you'll chat with a PDF book.

---

## 📂 What's in This Folder

| File | What it does | How often you run it |
|---|---|---|
| [`docker-compose.yaml`](docker-compose.yaml) | Starts Qdrant, the vector database | Keep it running |
| [`index.py`](index.py) | Reads the PDF and stores it in Qdrant | **Once** per document |
| [`chat.py`](chat.py) | Takes a question and answers from the PDF | Every question |
| 🎨 `rag_explained.excalidraw` | Diagrams (open at excalidraw.com) | |

---

## ☕ The Analogy: An Open-Book Exam

A **closed-book exam** means answering from memory. If you forgot, you guess. That's a plain LLM.

An **open-book exam** lets you find the right page and answer from it. That's RAG:

| Letter | Step | In the exam |
|---|---|---|
| **R** | Retrieval | Find the right pages |
| **A** | Augmented | Put them next to the question |
| **G** | Generation | Write the answer |

You wouldn't read 600 pages during the exam. You'd add **sticky notes** beforehand. That preparation is called **indexing**.

---

# 🌱 Part 1: The Basics

## 1️⃣ Embeddings: Turning Meaning into Numbers

An **embedding** turns text into a list of numbers that captures its meaning. Similar meanings land close together, like shops on a map:

```
"masala tea"   📍📍  "spiced chai"          close together


                               📍 "car engine repair"   far away
```

So a search for "copying data to several machines" can find a page about **replication**, even with no words in common.

## 2️⃣ Vector Database

A normal database is good at **exact** matches. A **vector database** like Qdrant is good at finding the **closest meaning**, quickly, among thousands of chunks.

## 3️⃣ Two Separate Pipelines

```mermaid
flowchart TB
    subgraph I["📥 INDEXING: once, with index.py"]
      A["PDF"] --> B["Chunks"] --> C["Embeddings"] --> D[("Qdrant")]
    end
    subgraph Q["💬 QUERY: every question, with chat.py"]
      E["Question"] --> F["Embedding"] --> G["Closest chunks"] --> H["Prompt"] --> J["LLM answer + page"]
    end
    D --> G
```

---

# 🔧 Part 2: How This Project Works

## 4️⃣ Indexing (`index.py`)

**Load** the PDF. You get one document per page, with its page number:

```python
docs = PyPDFLoader(file_path=pdf_path).load()
```

**Chunk** it into smaller passages:

```python
text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=4000)
chunks = text_splitter.split_documents(documents=docs)
```

**Embed and store** them:

```python
QdrantVectorStore.from_documents(
    documents=chunks, embedding=embedding_model,
    url="http://localhost:6333", collection_name="learning_rag",
)
```

### ✂️ Why chunk, and why overlap?

Search works best on focused passages. A chunk about ten topics matches none of them well. **Overlap** repeats the end of one chunk at the start of the next, so a sentence on the border isn't lost.

| Chunks too small | Chunks too big |
|---|---|
| Lose their context | Blur several topics together |
| "It improves this", but what is "it"? | More tokens, higher cost |

> 📏 These sizes count **characters**, not words. A PDF page usually has fewer than 10,000 characters, so here most chunks are simply **one whole page**. Try `chunk_size=1000, chunk_overlap=200` and compare the answers.

## 5️⃣ Asking (`chat.py`)

```python
# 1. Retrieve: 4 closest chunks by default
search_results = vector_db.similarity_search(query=user_query)

# 2. Augment: put text, page number and file into the prompt
context = "\n\n\n".join([...])
SYSTEM_PROMPT = f"""Answer only from this context ... context: {context}"""

# 3. Generate
response = client.chat.completions.create(model="gpt-4o", messages=[...])
```

> 🐛 **Fix this first:** in `chat.py`, `SYSTEM_PROMPT = """` is missing its **`f`**. Without it the LLM sees the literal word `{context}`, not your PDF. It's an open-book exam where nobody handed over the book. Change it to `f"""`.

> ⚠️ **Use the same embedding model for indexing and asking.** Two different models are two different maps, so the positions don't match.

---

## ▶️ Run It

You need Docker running and `OPENAI_API_KEY` in `.env`. From the repo root:

```bash
source .venv/bin/activate
docker compose -f 25_RAG_AI_Agent/docker-compose.yaml up -d
python 25_RAG_AI_Agent/index.py      # once; uses OpenAI credits
python 25_RAG_AI_Agent/chat.py
```

Browse the stored chunks at **http://localhost:6333/dashboard**.

> ⚠️ **Running `index.py` again adds the same chunks again**, so search returns duplicates. To rebuild, delete the `learning_rag` collection in the dashboard first, or pass `force_recreate=True` to `from_documents`.

> 💾 The compose file has no volume, so **deleting the container deletes your index**. To keep it, add:
> ```yaml
>     volumes:
>       - qdrant_data:/qdrant/storage
>
> volumes:
>   qdrant_data:
> ```
> (`volumes:` goes under `vector-db`; the last two lines go at the very left.)

---

# 🚀 Part 3: Going Further

## 6️⃣ Why Basic RAG Struggles in Real Life

| What goes wrong | Why | Fix |
|---|---|---|
| Misses "error E-4021" | Embeddings blur exact codes | **Hybrid search**: meaning + keywords |
| Right chunk ranked too low | First search is fast but rough | **Rerank**: fetch 50, keep the best 5 |
| "What about that one?" fails | No memory of the chat | **Rewrite** the question using history |
| Invents an answer | Nothing relevant was found | Allow **"I don't know"** |
| Shows secret files | No access check | Filter by permission **before** the LLM |
| Old answers | Index is out of date | Re-index when files change |

**Reranking** is like hiring: skim 50 CVs quickly, then interview the best 5 properly.

## 7️⃣ When Answers Are Wrong, Check in This Order

1. **Retrieval:** print `search_results`. Is the right page there?
2. **Prompt:** print `SYSTEM_PROMPT`. Did the text get in?
3. **Model:** only then try a different LLM.

If retrieval brings the wrong page, even the best model gives a wrong answer.

## 8️⃣ Measure, Don't Guess

Write about 20 questions you know the answers to. After every change, check:

- Was the correct page **retrieved**?
- Is the answer **supported** by that page?

Otherwise you're tasting only one cup and calling the whole pot good.

## 9️⃣ RAG, Long Prompt or Fine-Tuning?

| Situation | Use |
|---|---|
| A few short documents | Paste them into the prompt |
| Many or changing facts | **RAG** |
| A special style or behaviour | Fine-tuning |

**Is this an agent?** Not quite yet: it always does one search, then answers. In **agentic RAG**, the LLM decides whether to search, what to search for, and whether to search again (topics 24 and 28).

---

## ⚠️ Common Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| Connection refused on 6333 | Qdrant isn't running | `docker compose ... up -d` |
| Collection `learning_rag` not found | Not indexed, or container was deleted | Run `index.py` |
| Answer ignores the PDF | Missing `f` before the prompt | `f"""..."""` |
| Same chunk appears repeatedly | Indexed more than once | Delete the collection, index again |
| Text comes out empty | The PDF is scanned pictures | Use OCR first |

---

## 📖 Jargon Buster

| Term | Plain meaning |
|---|---|
| **Embedding / vector** | Numbers that represent meaning |
| **Chunk** | A small passage of a document |
| **Overlap** | Text repeated between neighbouring chunks |
| **Vector database** | Storage built for finding similar meanings |
| **Collection** | Qdrant's version of a table |
| **Metadata** | Extra details, like page number and file |
| **Top-k** | How many chunks to fetch |
| **Hallucination** | A confident but made-up answer |

---

## 🧪 Try It Yourself

1. 🌱 Print the page number of each search result, then check it in the PDF.
2. 🔧 Ask something that isn't in the book. Improve the prompt until it says "I don't know".
3. 🔧 Compare `k=2` and `k=8` in `similarity_search(query=..., k=...)`.
4. 🚀 Index a second PDF and show which file each answer came from.

---

## 🎯 Key Takeaways

1. RAG is an **open-book exam**: retrieve, augment, generate.
2. **Index once, ask many times**, with the same embedding model.
3. **Good retrieval matters most.** Check it first.
4. Show **sources**, and let the model say "I don't know".

⬅️ **Previous:** [24_Agentic_AI_Development](../24_Agentic_AI_Development/Readme.md) | ➡️ **Next:** [26_Scalable_RAG_Using_Async](../26_Scalable_RAG_Using_Async/Readme.md)

# 🤖 Generative AI Foundations: How an LLM Actually Works

> **The idea in one line:** an LLM turns your text into numbers, works out what those numbers *mean* in context, and then guesses the **next token**, over and over, until the answer is complete.

These notes walk through that journey one step at a time: **tokens → embeddings → positions → attention → the Transformer → the next token.** Each section explains the idea in plain English first, then adds a picture, an example, and the jargon.

---

## 📂 What's in This Folder

| Item | What it is |
|---|---|
| [`01_tokenization/`](01_tokenization/) | Your first code: turning text into tokens with `tiktoken` |
| `gen_ai_foundations.excalidraw` | Hand-drawn class notes: how an LLM works, tokens, the Transformer diagram |
| `vector_embeddings.excalidraw` | A detailed visual board: **Part 1** embeddings, **Part 2** the Transformer |
| [`images/`](images/) | Pictures used in this README (exported from the boards) |

📝 Open the `.excalidraw` files with the **Excalidraw** extension in VS Code, or drag them onto [excalidraw.com](https://excalidraw.com).

---

## 🗺️ The Big Picture First

Keep this map in mind. Every section below zooms into one box.

```mermaid
flowchart LR
    A["📝 Your text<br/>'Hey there! I am'"] --> B["✂️ Tokenizer<br/>text → token IDs"]
    B --> C["🔢 Embeddings<br/>IDs → meaning vectors"]
    C --> D["📍 + Positions<br/>who comes where"]
    D --> E["🧠 Transformer blocks × N<br/>attention + feed forward"]
    E --> F["📊 Linear + Softmax<br/>% for every token"]
    F --> G["✅ Pick next token<br/>'good'"]
    G -. "add it and repeat<br/>until &lt;End&gt;" .-> A
```

| Step | Question it answers | Section |
|---|---|---|
| Tokenization | How does text become numbers? | 2 |
| Embeddings | How do numbers carry **meaning**? | 3 |
| Positional encoding | How does the model know word **order**? | 4 |
| Attention | How do words understand **each other**? | 5 |
| Transformer | How is it all wired together? | 6 |
| Generation | How does an answer get written? | 7 |

---

## 1️⃣ What Is an LLM? What Is GPT?

An **LLM (Large Language Model)** is a program trained on huge amounts of text to do one job really well: **predict the next token.**

**GPT** stands for:

| Letter | Word | Meaning |
|---|---|---|
| **G** | Generative | It *creates* new text |
| **P** | Pre-trained | It already learned from a huge amount of text before you use it |
| **T** | Transformer | The model design it's built on (see section 6) |

### 🔁 It writes one token at a time

When you ask *"Hey there!"*, the model doesn't produce a whole reply in one go. It predicts **one token**, adds it to the text, and runs again:

```
Hey There!                 → predicts "I"
Hey There! I               → predicts "am"
Hey There! I am            → predicts "good"
Hey There! I am good       → predicts <End>   ✋ stop
```

💡 This is why chat replies appear word by word on screen. Each new word is one more full pass through the model.

---

## 2️⃣ Tokenization: Text → Numbers

### 🤔 Why do we need it?

A computer can't read letters. It can only do maths on numbers. **Tokenization** splits text into small pieces called **tokens** and gives each one a number, its **token ID**.

> **Token** = a piece of text the model reads: a whole word, part of a word, a space, or a punctuation mark.

### 🧪 The code (`01_tokenization/main.py`)

```python
import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")   # the tokenizer GPT-4o uses

text = "Hey there! My name is Jeet Yadav"
tokens = enc.encode(text)                     # text → list of IDs
print(f"Tokens: {tokens}")

decoded = enc.decode(tokens)                  # IDs → text again
print(f"Decoded: {decoded}")
```

**Output:**

```
Tokens: [25216, 1354, 0, 3673, 1308, 382, 4678, 292, 865, 110810]
Decoded: Hey there! My name is Jeet Yadav
```

### 🔍 What got split where

| Token | `Hey` | ` there` | `!` | ` My` | ` name` | ` is` | ` Je` | `et` | ` Y` | `adav` |
|---|---|---|---|---|---|---|---|---|---|---|
| **ID** | 25216 | 1354 | 0 | 3673 | 1308 | 382 | 4678 | 292 | 865 | 110810 |

Things to notice:

- **The space is part of the token.** ` there` (with its leading space) is a different token from `there`.
- **Common words = 1 token.** Rare words get split. "Jeet" becomes ` Je` + `et`, and "unbelievable" becomes `un` + `bel` + `ievable`.
- **Punctuation is its own token.** `!` is token `0`.
- **`decode()` reverses it.** Turning IDs back into text is called **detokenization**.

### 📚 Key facts about tokenizers

| Fact | Detail |
|---|---|
| **Vocabulary** | The full list of tokens a tokenizer knows. GPT-4o's `o200k_base` has about **200,000** tokens. |
| **Different models, different tokenizers** | `tiktoken.list_encoding_names()` → `gpt2`, `cl100k_base`, `o200k_base`, ... The same text gives **different IDs** in each. |
| **Token IDs carry no meaning** | An ID is just a label, like a roll number. Token 4678 isn't "more" than token 292, and neighbouring IDs aren't related. |
| **Other languages cost more** | `"Hello"` is **1** token, but `"नमस्ते"` is **4**. English usually fits into fewer tokens. |
| **Tokens = money and limits** | APIs charge per token, and the **context window** (how much the model can read at once) is measured in tokens. |

### 💬 Chat messages are tokens too

When you chat, your message gets wrapped in special **marker tokens** that say who is speaking. In your notes it looks like this:

```
<|im_start|>system<|im_sep|> ... <|im_end|>
<|im_start|>user<|im_sep|>Hey How are you! ...<|im_end|>
<|im_start|>assistant<|im_sep|>
```

So the model knows where the system instructions, your message, and its own reply begin and end.

🔗 **Try it visually:** [tiktokenizer.vercel.app](https://tiktokenizer.vercel.app/) colours each token so you can see exactly how text is split.

---

## 3️⃣ Vector Embeddings: Numbers That Carry Meaning

### 🚨 The problem with token IDs

Take `"I want a cheap phone"` and `"budget smartphone deals"`. They mean nearly the same thing, but they share almost no words and have completely different token IDs. Token IDs tell the model **which** piece of text it has, but not **what it means**.

We need numbers where **similar meaning = similar numbers.** Those numbers are an **embedding**.

> **Vector embedding** = a fixed-length list of numbers (usually decimals) that represents the **meaning** of a piece of text (or an image, or audio), so that similar meanings sit close together.

### 🗺️ Analogy: Google Maps, but for meaning

On a map, every place has 2 numbers: **(latitude, longitude)**.

- Bengaluru `(12.97, 77.59)` and Mysuru `(12.30, 76.64)` have close numbers, so they're close places.
- London `(51.51, -0.13)` has very different numbers, so it's far away.

An embedding gives every word or sentence **coordinates for meaning**. The only difference is that a map uses 2 numbers, while an embedding uses **hundreds or thousands** (for example, 1536).

![A meaning map: similar words form clusters](images/meaning_map.png)

Words with similar meanings form **clusters**: animals together, food together, vehicles together. `cat` sits next to `kitten` and far from `truck`.

### 🧮 A toy example you can follow by hand

Imagine describing every word with 4 questions, each scored from 0 to 1:

![Toy example: four features per word](images/toy_example.png)

| Word | alive? | food? | wheels? | small? | → Embedding |
|---|---|---|---|---|---|
| cat | 1.0 | 0.0 | 0.0 | 0.6 | `[1.0, 0.0, 0.0, 0.6]` |
| kitten | 1.0 | 0.0 | 0.0 | 0.9 | `[1.0, 0.0, 0.0, 0.9]` |
| apple | 0.1 | 1.0 | 0.0 | 0.7 | `[0.1, 1.0, 0.0, 0.7]` |
| car | 0.0 | 0.0 | 1.0 | 0.1 | `[0.0, 0.0, 1.0, 0.1]` |

⚠️ **In real embeddings, nobody chooses the questions.** The model *learns* hundreds of features by reading huge amounts of text, and those features have no human-readable names. The toy version just shows the idea.

### 📐 Measuring similarity: cosine similarity

Think of each embedding as an **arrow** pointing out from the centre. To compare two meanings, look at the **angle** between their arrows:

![Cosine similarity: the angle between arrows](images/cosine_similarity.png)

| Angle | Cosine score | Meaning |
|---|---|---|
| Same direction | ≈ **1** | Very similar |
| Right angle (90°) | ≈ **0** | Unrelated |
| Opposite (180°) | ≈ **−1** | Opposite |

The formula, in words: **multiply matching numbers and add them up (the dot product), then divide by both arrows' lengths.**

```python
import math

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))     # how much they point the same way
    size_a = math.sqrt(sum(x * x for x in a))  # length of arrow a
    size_b = math.sqrt(sum(y * y for y in b))  # length of arrow b
    return dot / (size_a * size_b)

cat    = [1.0, 0.0, 0.0, 0.6]
kitten = [1.0, 0.0, 0.0, 0.9]
apple  = [0.1, 1.0, 0.0, 0.7]
car    = [0.0, 0.0, 1.0, 0.1]

print(round(cosine(cat, kitten), 2))   # 0.98  → very similar
print(round(cosine(cat, apple), 2))    # 0.36  → a little (both 'small')
print(round(cosine(cat, car), 2))      # 0.05  → unrelated
```

### 🏭 How real embeddings are made

![From sentence to embedding](images/embedding_pipeline.png)

```
"I love chai" → tokenizer → [40, 3047, 73225] → embedding model → [0.021, -0.83, 0.47, ... 1536 numbers] → vector database
```

⚠️ **Always use the same embedding model** for everything you compare. Two different models put meanings at different coordinates, so their vectors can't be compared.

### ✨ Meaning maths

Because meaning is now numbers, you can do arithmetic with it. Early word-embedding models (word2vec) famously showed:

```
king − man + woman ≈ queen
```

Start at "king", remove the "male" direction, add the "female" direction, and you land near "queen".

### 🛠️ Where embeddings are used

| Use | Example |
|---|---|
| 🔎 **Semantic search** | Search "cheap phone", find "budget smartphone". It matches meaning, not exact words. |
| 🤖 **RAG chatbots** | Find the most relevant chunks of your PDFs, then give them to the LLM to answer from. |
| 🎬 **Recommendations** | "You liked this movie, here are ones close to it." |
| 🧹 **Duplicates and grouping** | Spot two support tickets that say the same thing, or group 10,000 reviews by topic. |

### 🆚 Token vs embedding

| | Token ID | Embedding |
|---|---|---|
| What it is | One number | A long list of numbers |
| Analogy | A **roll number** | A **full profile** of the student |
| Carries meaning? | ❌ No, it's just a label | ✅ Yes |
| Can be compared? | ❌ | ✅ With cosine similarity |
| Example for "cat" | `8837` | `[1.0, 0.0, 0.0, 0.6, ...]` |

---

## 4️⃣ Positional Encoding: Word Order Matters

Compare these two:

```
Dog ate Cat     🐕 → 🐈   (bad day for the cat)
Cat ate Dog     🐈 → 🐕   (bad day for the dog)
```

**Same words, completely different meaning.** Only the **order** changed.

Here's the catch: attention (next section) looks at all tokens **at the same time**, like a bag of words. On its own, it can't tell which word came first.

**Positional encoding** fixes this by adding a bit of "where am I?" information to every token's vector:

```
final vector for a token = meaning vector (embedding) + position vector
                           "what am I?"                 "where am I?"
```

Now "Dog" at position 1 and "Dog" at position 3 have slightly different vectors, so the model can tell *who ate whom*. In the Transformer diagram this is the **~ wave** joined by a **⊕ (plus)**.

---

## 5️⃣ Self-Attention: Words Talking to Each Other

> **Self-attention** lets each token's vector "talk" to every other token in the same text, and update itself with the context it finds.

### 🐱 Who is "it"?

*"The cat sat on the mat because **it** was tired."*

You instantly know "it" means the cat. The model works this out with attention:

![Attention: 'it' looks most at 'cat'](images/attention.png)

"it" pays the most attention to **cat**, so the vector for "it" absorbs cat-meaning. After attention, "it" effectively means "the tired cat". *(The percentages in the picture are illustrative.)*

### 🔑 Query, Key, Value: how a token decides who to look at

Every token creates three vectors:

| Vector | Question it answers | Library analogy |
|---|---|---|
| **Query (Q)** | "What am I **looking for**?" | What you type into the search bar |
| **Key (K)** | "What do I **offer**?" | The title on each book's spine |
| **Value (V)** | "What **information** do I pass on?" | The content inside the book |

The recipe:

1. Compare my **Query** with every token's **Key** to get a score for each one.
2. Run **softmax** on the scores, which turns them into percentages that add up to 100%.
3. Blend everyone's **Value**, weighted by those percentages.

### 🧠 Multi-head attention

One attention pass might focus on *grammar*. Another might focus on *who did what*, another on *time*. **Multi-head attention** runs several attention "heads" side by side, each free to notice something different, then combines what they found.

### 🙈 Masked attention

When **generating** text, a token may only look at tokens **before** it, never after. Otherwise it could "cheat" by seeing the word it's supposed to predict. It's like covering the answer key while doing a test. This is called **masked** (or causal) attention, and it's what GPT uses.

---

## 6️⃣ The Transformer Architecture

The **Transformer** was introduced in the 2017 paper *"Attention Is All You Need"*. It's the design behind GPT, Llama, and almost every modern LLM.

### 🖼️ The original diagram

<p align="center">
  <img src="images/transformer_architecture.png" alt="Transformer architecture from 'Attention Is All You Need'" width="420"/>
</p>

- **Left tower = Encoder.** It reads and **understands** the input.
- **Right tower = Decoder** (red box). It **writes** the output, one token at a time.
- **Nx** = the block is stacked **N times** (6 in the original paper; big modern models use many more).

### 🔢 Every part, explained

![The Transformer, annotated part by part](images/transformer_annotated.png)

Follow the numbers in order:

| # | Part | What it does, in plain English |
|---|---|---|
| 1 | **Inputs → Input Embedding** | Text is tokenized, and each token ID is swapped for its embedding vector (section 3). |
| 2 | **Positional Encoding** (~ and ⊕) | Adds "where am I in the sentence?" to each vector (section 4). |
| 3 | **Multi-Head Attention** | Every token looks at every other token and gathers context (section 5). |
| 4 | **Add & Norm** | **Add** = keep the original vector and add the new info on top (a *residual connection*, so nothing gets lost). **Norm** = rescale the numbers so they stay stable (*layer normalization*). |
| 5 | **Feed Forward** | Each token "thinks" on its own: a small neural network refines its vector. |
| 6 | **Encoder × N** | Steps 3–5 stacked N times. Each layer understands the text a bit more deeply. |
| 7 | **Outputs (shifted right) → Output Embedding** | The words written so far go back in. "Shifted right" means each position only sees the words *before* it. |
| 8 | **Masked Multi-Head Attention** | Attention with no peeking at future words. |
| 9 | **Multi-Head Attention** (middle) | **Cross-attention**: the decoder looks at the encoder's understanding of the input, for example reading the English while writing Hindi. |
| 10 | **Decoder × N** (red box) | Steps 8, 9 and feed forward, stacked N times. **GPT is only this part.** |
| 11 | **Linear** | Gives a raw score (a **logit**) to *every* token in the vocabulary: "how likely is this to come next?" |
| 12 | **Softmax → Output Probabilities** | Turns those scores into percentages that add up to 100%. One token is picked. |

### 🏷️ Three kinds of Transformer

| Type | Which part of the diagram | Good at | Examples |
|---|---|---|---|
| **Encoder only** | Left tower | **Understanding** text: search, classification, embeddings | BERT, most embedding models |
| **Decoder only** | Right tower (no cross-attention) | **Writing** text: chat, code, stories | GPT, Llama, most of today's chat LLMs |
| **Encoder + Decoder** | The full diagram | **Turning one text into another**: translation | The original 2017 model, T5 |

### 🏆 Why the Transformer won

Older models (RNNs) read text **one word at a time**, left to right, and tended to forget words from long ago. Attention looks at **all tokens at once**. That makes it much faster to train on GPUs, and better at linking words that are far apart.

---

## 7️⃣ Putting It All Together: How GPT Writes an Answer

![Walkthrough: how GPT writes 'Hey there! I am good'](images/gpt_walkthrough.png)

1. **Text so far:** `"Hey there! I am"`
2. **Tokenize:** `[25216, 1354, 0, 357, 939]` (real `o200k_base` IDs)
3. **Embed + add positions:** each ID becomes a meaning vector that also knows its position
4. **N decoder blocks:** masked attention gathers context, feed forward refines it, repeated N times
5. **Linear + Softmax:** a probability for every token in the vocabulary, e.g. `good 62%`, `fine 21%`, `here 9%`, ... *(made-up numbers)*
6. **Pick a token:** "good"
7. **Repeat:** feed `"Hey there! I am good"` back in, until the model picks `<End>`

> 📏 **Context window** = the maximum number of tokens the model can look at in one pass. Anything beyond it is simply not seen.

---

## 📖 Jargon Buster

| Term | Plain-English meaning |
|---|---|
| **LLM** | Large Language Model: a huge model trained to predict the next token |
| **Token** | A piece of text (word, part of a word, or symbol) the model reads |
| **Token ID** | The number given to a token. It's a label, not a meaning |
| **Tokenizer** | The tool that splits text into tokens and back (`tiktoken`) |
| **Vocabulary** | Every token a tokenizer knows (~200,000 for `o200k_base`) |
| **Detokenization** | Turning token IDs back into text (`decode`) |
| **Vector** | Just a list of numbers, like `[0.2, -0.5, 0.9]` |
| **Embedding** | A vector that represents *meaning* |
| **Dimension** | How many numbers are in a vector (e.g. 1536) |
| **Embedding model** | The model that turns text into embeddings |
| **Vector space** | The imaginary "map" where all vectors live. Close = similar |
| **Cosine similarity** | A score from −1 to 1 based on the angle between two vectors |
| **Semantic search** | Searching by meaning, not by exact keywords |
| **Vector database** | A database built to store vectors and quickly find the nearest ones |
| **Chunk** | A small piece of a long document. We embed chunks, not whole books |
| **RAG** | Retrieval-Augmented Generation: find relevant chunks, then let the LLM answer using them |
| **Positional encoding** | Extra numbers that tell the model *where* each token sits |
| **Attention / Self-attention** | Tokens looking at each other to gather context |
| **Query / Key / Value** | Per-token vectors: what I want / what I offer / what I pass on |
| **Multi-head attention** | Several attentions in parallel, each noticing different things |
| **Masking** | Hiding future tokens so the model can't cheat |
| **Encoder** | The part that understands input (left tower) |
| **Decoder** | The part that generates output (right tower) |
| **Residual connection** | The "Add" in Add & Norm: original + new, so nothing is lost |
| **Layer normalization** | The "Norm": keeps numbers in a healthy range |
| **Feed-forward network** | A small neural network applied to each token separately |
| **Logits** | Raw scores for every possible next token (before softmax) |
| **Softmax** | Turns scores into probabilities that add up to 1 |
| **Context window** | The max number of tokens the model can read at once |
| **Parameters** | The numbers a model learned during training ("70B" = 70 billion of them) |

---

## ⚠️ Common Misconceptions

| ❌ Myth | ✅ Reality |
|---|---|
| "1 token = 1 word" | A token can be a word, part of a word, a space plus a word, or a symbol. On average, an English word is a bit more than one token. |
| "Token IDs mean something" | They're just labels. Meaning lives in the **embeddings**. |
| "The model writes the whole answer at once" | It writes **one token at a time**, re-reading everything so far each time. |
| "Embeddings from any model can be compared" | Only embeddings from the **same model** can be compared. |
| "Attention is magic" | It's a weighted average: score, softmax, then blend the values. |
| "GPT uses the whole Transformer diagram" | GPT is **decoder-only**: just the right tower, without cross-attention. |

---

## ▶️ Running the Code

```bash
cd /path/to/Python
source .venv/bin/activate
pip install -r 18_Generative_foundation/01_tokenization/requirements.txt

python 18_Generative_foundation/01_tokenization/main.py
```

🧪 **Try these experiments in `main.py`:**

```python
print(len(enc.encode("Hello")))        # 1 token
print(len(enc.encode("नमस्ते")))        # 4 tokens: non-English often costs more
print([enc.decode([t]) for t in enc.encode("unbelievable")])   # ['un', 'bel', 'ievable']
print(tiktoken.list_encoding_names())  # all tokenizers tiktoken knows
```

---

## 🎯 Key Takeaways

1. An LLM's one job is to **predict the next token**, and it repeats that until the answer is done.
2. **Tokenization** turns text into token IDs. IDs are labels, not meaning.
3. **Embeddings** turn tokens into vectors where **similar meaning = nearby numbers**.
4. **Cosine similarity** measures how alike two embeddings are (close to 1 = similar).
5. **Positional encoding** adds word order, so "Dog ate Cat" ≠ "Cat ate Dog".
6. **Self-attention** lets every token gather context from the others, using Query, Key and Value.
7. A **Transformer** stacks attention + feed forward blocks N times, then uses Linear + Softmax to choose the next token.
8. **GPT is a decoder-only Transformer**, run in a loop, one token at a time.

---

## 🔗 Further Learning

- 🎨 [Tiktokenizer](https://tiktokenizer.vercel.app/): see how text is split into tokens
- 📄 [Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762): the original Transformer paper
- 🖼️ [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/): a famous visual guide by Jay Alammar

---

> ☕ *Text becomes tokens, tokens become meaning, meaning finds context, and context predicts the next word. That's the whole magic, one token at a time.*

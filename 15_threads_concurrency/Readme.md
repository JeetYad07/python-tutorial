# ☕ Threads & Processes: The Chai Shop Guide

> **The idea in one line:** threads are **more hands in the same kitchen**, while processes are **more kitchens**. Pick the right one and your chai is served twice as fast; pick the wrong one and nothing gets faster.

---

## 🧠 The Mental Model: Concurrency vs Parallelism

Open `concurrency_vs_parallelism.excalidraw` for the full picture. Here's the short version, with two orders: **Order A (Masala chai)** and **Order B (Ginger chai)**.

### 1. Concurrency: ONE worker, switching between tasks

```
Worker 1 │ boil A │ boil B │ add tea A │ add tea B │ pour A │ pour B │   → both done at t=6
```

While A's water boils, the worker doesn't stand there staring. He starts B. The switching is so fast it **looks** simultaneous, but it's really **interleaving**.

### 2. Parallelism: MANY workers, truly at the same time

```
Worker 1 (core 1) │ boil A │ add tea A │ pour A │   → A done at t=3
Worker 2 (core 2) │ boil B │ add tea B │ pour B │   → B done at t=3
```

It's the same total work, finished in **half the time**, because two CPU cores are working at once.

| | Concurrency | Parallelism |
|---|---|---|
| Workers | One, switching tasks | Many, each on its own task |
| Shines when | Tasks spend time **waiting** (I/O) | Tasks spend time **computing** (CPU) |
| Python tool | `threading` (and `asyncio`) | `multiprocessing` |

---

## 🔒 The Villain of the Story: The GIL

Python (CPython) has a **Global Interpreter Lock**, a rule that says **only one thread can run Python code at a time**.

🍵 **Chai shop version:** your kitchen has many baristas but **only one stove knob**. Whoever holds the knob gets to cook.

- **Waiting tasks** (sleep, network, files): a thread **lets go of the knob** while it waits, so others can cook. ✅ Threads work great.
- **Computing tasks** (counting, number crunching): every thread wants the knob **all the time**. They just take turns. ❌ Threads give no speedup.
- **Processes** each get their **own kitchen with its own knob**, so there's no fight. ✅ True parallelism.

---

## 📂 What's in This Folder

| File | Concept | What you learn |
|---|---|---|
| `01_threading.py` | First threads | Take orders and brew chai at the same time |
| `02_multiprocessing.py` | First processes | 3 chai makers in separate processes |
| `03_gil_threading.py` | GIL vs threads | CPU work with threads: no speedup 😢 |
| `04_gil_multiprocessing.py` | Beating the GIL | CPU work with processes: real speedup 🚀 |
| `05_thread_one.py` | Threads for waiting | Milk + bun are ready in 5s, not 8s |
| `06_thread_two.py` | Passing arguments | `args=(...)` to give each thread its own work |
| `07_thread_download.py` | Real-world I/O | Download 3 images in parallel |
| `08_thread_lock.py` | Race conditions | Why shared data needs a `Lock` |
| `09_process_one.py` | Threads vs processes | 59s → 30s on a CPU-heavy job |
| `10_process_queue.py` | Talking between processes | Send results back with a `Queue` |
| `11_process.value.py` | Shared memory | One counter shared by 4 processes |

---

## 🧵 Part 1: Threads (More Hands, Same Kitchen)

### 1️⃣ `01_threading.py`: Your First Threads

```python
order_thread = threading.Thread(target=take_orders)
brew_thread  = threading.Thread(target=brew_chai)

order_thread.start()   # 🏁 go!
brew_thread.start()

order_thread.join()    # ⏳ wait till done
brew_thread.join()
```

| Step | What it means |
|---|---|
| `Thread(target=func)` | Hire a helper and tell them the job (don't put `()` after the name, just pass the function) |
| `.start()` | The helper begins working **in the background** |
| `.join()` | "I'll wait here until you're done" |

⏱️ Taking orders takes 6s and brewing takes 9s. Together they take about **9s**, not 15s, because the two jobs overlap.

💡 Without `.join()`, the line `"All orders are taken..."` could print **before** the work is actually finished.

### 2️⃣ `05_thread_one.py` & `06_thread_two.py`: Breakfast in Parallel

```python
t1 = threading.Thread(target=prepare_chai, args=("Masala Tea", 2))
t2 = threading.Thread(target=prepare_chai, args=("Ginger Tea", 4))
```

- **Total time = the slowest task**, not the sum of all of them:
  - Milk (3s) + bun (5s) → about **5s**
  - Masala (2s) + Ginger (4s) → about **4s**
- `args` must be a **tuple**. For a single argument, don't forget the comma: `args=(url,)` ✅, not `args=(url)` ❌

### 3️⃣ `07_thread_download.py`: Real Downloads

```python
for url in urls:
    t = threading.Thread(target=download, args=(url,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()
```

🌐 `requests.get()` spends most of its time **waiting for the server**. While one thread waits, the others download. So 3 images take about as long as **1** image.

📌 This is the **start-all-then-join-all** pattern. Start every thread in one loop and join in a separate loop. If you `join()` inside the first loop, the threads run one after another again.

### 4️⃣ `08_thread_lock.py`: The Race Condition 🏎️💥

```python
counter = 0
def increment():
    global counter
    for _ in range(1_000_000):
        counter += 1      # ⚠️ not safe!
```

10 threads × 1,000,000 should give **10,000,000**, but you may get less, and a different number on each run. Why?

`counter += 1` is actually **3 steps**: read → add → write.

```
Thread A reads 5
Thread B reads 5      ← both saw 5!
Thread A writes 6
Thread B writes 6     ← one increment is LOST 😱
```

🍵 **Chai shop version:** two baristas look at the order board, both see "5 cups", both write "6". One cup is never counted.

✅ **The fix: use the lock** (the file creates one but doesn't use it yet, so it shows the problem):

```python
def increment():
    global counter
    for _ in range(1_000_000):
        with lock:            # 🔒 one barista at the board at a time
            counter += 1
```

Now the answer is always **10,000,000**.

---

## 🏭 Part 2: Processes (More Kitchens)

### 5️⃣ `02_multiprocessing.py`: Your First Processes

```python
if __name__ == "__main__":
    chai_makers = [
        Process(target=brew_chai, args=(f"Chai Maker #{i+1}",))
        for i in range(3)
    ]
    for p in chai_makers: p.start()
    for p in chai_makers: p.join()
```

The API looks almost the same as threads: `Process` instead of `Thread`, with the same `.start()` and `.join()`. But each one is a **separate Python program** with its own memory and its own GIL.

🚨 **`if __name__ == "__main__":` is required.** On macOS and Windows, every new process **re-imports your file**. Without this guard, each child would start new children, which would start more children... 💣

⚠️ It must be spelled exactly `"__main__"`, with two underscores on each side. `"main"` is never true, so nothing runs and there's no error message.

### 6️⃣ `03` vs `04`: Watching the GIL in Action

Both files count to 100 million, twice.

| File | Tool | What happens |
|---|---|---|
| `03_gil_threading.py` | 2 threads | They **take turns** holding the GIL. It's about as slow as doing the work one after the other 🐢 |
| `04_gil_multiprocessing.py` | 2 processes | They run on **2 cores at once**, in about half the time 🚀 |

### 7️⃣ `09_process_one.py`: The Proof in Numbers

The same CPU-heavy job (adding up 1 billion numbers), run twice in parallel:

| Approach | Time taken |
|---|---|
| 🧵 2 threads | **59.47 s** |
| 🏭 2 processes | **30.61 s** |

You get about a **2× speedup** just by switching `Thread` → `Process`. That's the GIL being bypassed. ✨

### 8️⃣ `10_process_queue.py`: Passing Messages with a `Queue`

```python
def prepare_chai(queue):
    queue.put("Masala Chai is ready.")   # 📤 kitchen sends a message

queue = Queue()
p = Process(target=prepare_chai, args=(queue,))
p.start(); p.join()
print(queue.get())                       # 📥 counter receives it
```

Processes **don't share memory**. If a child process changes a normal variable, the parent never sees the change. A `Queue` is like a **serving hatch** between kitchens: one side puts things in, the other side takes them out. It's safe to use from any number of processes.

### 9️⃣ `11_process.value.py`: Shared Memory with `Value`

```python
counter = Value('i', 0)        # 'i' = integer, starting at 0

def increment(counter):
    for _ in range(100_000_000):
        with counter.get_lock():   # 🔒 same race problem, same fix
            counter.value += 1
```

- `Value` puts one number in **shared memory** that all processes can see.
- Race conditions happen with processes too, so `get_lock()` is required.
- ⚠️ Locking 100 million times is **very slow**, because the processes spend most of their time waiting in line for the lock. A faster pattern: let each process count in a **local variable**, then add its total to the shared value **once** at the end.

---

## 🗺️ Cheat Sheet: Threads or Processes?

| Your task is... | Example | Use this | Why |
|---|---|---|---|
| 🌐 **I/O-bound** (waiting) | downloads, APIs, DB, files, `sleep` | `threading` | A waiting thread releases the GIL |
| 🔥 **CPU-bound** (computing) | big loops, math, image processing | `multiprocessing` | Each process has its own GIL, so it uses all cores |
| 🌐 Lots of I/O with async libraries | thousands of web requests | `asyncio` (see folder 16) | Lighter than threads |

| Need to... | Threads | Processes |
|---|---|---|
| Share data | Directly (global variables), but use a `Lock` | `Queue`, `Value`, `Array`, `Manager` |
| Startup cost | Cheap ⚡ | Expensive 🐘 (a whole new Python) |
| Memory | Shared | Separate for each process |
| Crash isolation | One crash can affect all | Isolated 🛡️ |

---

## ⚠️ Common Mistakes

1. **`target=func()` instead of `target=func`**: the parentheses call the function right away, in the main thread.
2. **Missing comma in `args`**: `args=("Masala")` is just a string. You need `args=("Masala",)`.
3. **Forgetting `.join()`**: the main program moves on (or exits) before the work is done.
4. **`join()` inside the start loop**: the threads run one after another, and the parallelism is lost.
5. **Using threads for CPU-heavy work**: the GIL means no speedup. Use processes.
6. **No `if __name__ == "__main__":` with multiprocessing**: you get the endless spawn loop, or a `RuntimeError`.
7. **Shared counter without a lock**: you get a silently wrong answer.

---

## 🎯 Key Takeaways

- **Concurrency** = one worker juggling tasks. **Parallelism** = many workers at once.
- The **GIL** allows only one thread to run Python code at a time.
- **Threads → waiting (I/O)**. **Processes → computing (CPU).**
- `.start()` begins the work and `.join()` waits for it. Start them all first, then join them all.
- Shared data needs a **lock**, in both threads and processes.
- Processes talk through a **`Queue`** or **`Value`**, not normal variables.

> ☕ *Need more hands to wait on the stove? Hire threads. Need more stoves? Open more kitchens: processes.*

# ☕ Async Python: The Chai Shop Guide

> **The idea in one line:** async lets one worker serve many customers, as long as nobody makes the worker stand still and wait.

---

## 🧠 The Mental Model: One Chai Wala, Many Orders

Picture a chai stall with **one** chai wala (your program's single thread).

- **The bad way (blocking):** He puts chai on the stove and *stares at it* for 3 minutes. Three customers ordered? That's **9 minutes**.
- **The smart way (async):** He puts chai #1 on the stove, takes order #2 while it boils, then starts chai #3. All three are ready in about **3 minutes**.

The chai wala is the **event loop**. Each `await` is him saying, *"This needs time, let me go do something else meanwhile."*

```
Blocking  -> time.sleep(2)            # freezes everything 🥶
Non-Blocking -> await asyncio.sleep(2)  # "I'll wait, others can go ahead" 🏃
```

---

## 📂 What's in This Folder

| File | Concept | What you learn |
|---|---|---|
| `01_async_one.py` | Your first coroutine | `async def`, `await`, `asyncio.run()` |
| `02_async_two.py` | Running tasks together | `asyncio.gather()`: 3 teas in about 3s, not 9s |
| `03_async_three.py` | Real network I/O | Async HTTP calls with `aiohttp` |
| `04_async_threads.py` | Mixing in blocking code | `run_in_executor` + `ThreadPoolExecutor` |
| `05_async_process.py` | CPU work from async code | `run_in_executor` + `ProcessPoolExecutor` |
| `06_bgworker.py` | Background thread + async | A health logger running beside the event loop |
| `07_daemon.py` | Daemon threads | Background helpers that stop when the program ends |
| `08_non-daemon.py` | Non-daemon threads | Why a program can refuse to exit |
| `09_race_condition.py` | Race conditions | Shared data + many threads = lost updates |
| `10_deadlock.py` | Deadlocks | Two threads waiting on each other forever |

---

## 1️⃣ `01_async_one.py`: Your First Coroutine

```python
async def brew_chai():
    print("Your chai is brewing...")
    await asyncio.sleep(3)   # Non-blocking
    print("Chai is ready")

asyncio.run(brew_chai())
```

- `async def` creates a **coroutine**, a function that can pause and resume.
- `await` marks a **pause point**, where the loop is free to do other work.
- `asyncio.run()` starts the event loop, runs the coroutine, and closes the loop.

💡 Calling `brew_chai()` on its own does **nothing**. It just creates a coroutine object. Something has to run it, either `await` or `asyncio.run()`.

---

## 2️⃣ `02_async_two.py`: Brewing Many Teas at Once

```python
await asyncio.gather(
    brew("Masala Tea"),
    brew("Ginger Tea"),
    brew("Lemon Tea"),
)
```

`gather()` starts all the coroutines **together** and waits for all of them to finish.

| Version | Total time |
|---|---|
| `await asyncio.sleep(3)` | ⏱️ about **3 seconds** (they wait together) |
| `time.sleep(3)` | 🐢 about **9 seconds** (each one blocks the loop) |

🧪 **Try it:** in `02_async_two.py`, comment out the `await asyncio.sleep(3)` line and uncomment `time.sleep(2)`. Even though each wait is shorter, the total rises from about 3s to about **6s** (2s × 3), because the teas now brew one after another. That's the whole point of async, shown in one line.

---

## 3️⃣ `03_async_three.py`: Real-World I/O with `aiohttp`

```python
async with aiohttp.ClientSession() as session:
    tasks = [fetch_url(session, url) for url in urls]
    await asyncio.gather(*tasks)
```

- Every URL takes about 2 seconds to answer, and 3 requests still finish in about **2 seconds total**.
- `aiohttp` is an **async-native** HTTP library, so its waits *give control back* to the loop.
- ⚠️ The popular `requests` library is **blocking**. Using it inside async code freezes the loop. That's exactly the problem file 04 solves.

---

## 4️⃣ `04_async_threads.py`: When You *Must* Use Blocking Code

### 🚨 The problem

Async only works if **nothing blocks the event loop**. But plenty of real code *is* blocking:

- `requests.get(...)`, a sync HTTP library
- `sqlite3` and other sync database drivers
- reading and writing files
- older libraries with no async version

You can't rewrite all of them. So what do you do?

### ✅ The fix: send it to another thread

```python
def check_stock(item):
    print(f"Checking {item} in store...")
    time.sleep(3)              # Blocking 😬
    return f"{item} stock: 43"

async def main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result = await asyncio.gather(
            loop.run_in_executor(pool, check_stock, "Masala Chai"),
            loop.run_in_executor(pool, check_stock, "Ginger Chai"),
            loop.run_in_executor(pool, check_stock, "Lemon Chai"),
        )
        print(result)
```

🍵 **Chai shop version:** the chai wala hires a **helper** (a thread) to go check the godown stock. He keeps serving customers instead of walking to the godown himself.

### 🔍 Line by line

| Line | What it does |
|---|---|
| `asyncio.get_running_loop()` | Gets the event loop currently running `main()` |
| `ThreadPoolExecutor()` | Creates a team of helper threads. `with` shuts them down cleanly afterwards |
| `loop.run_in_executor(pool, func, arg)` | Hands `func(arg)` to a helper thread and returns a future right away |
| `await ...` | `main()` pauses, but the **loop stays free** for other tasks |
| `asyncio.gather(...)` | Waits for all three checks and collects their results in order |
| `print(result)` | Prints a list: `['Masala Chai stock: 43', 'Ginger Chai stock: 43', 'Lemon Chai stock: 43']` |

### ⏱️ Why `gather` matters here

With a single `run_in_executor` call there's nothing to overlap, so it takes 3 seconds either way. With `gather`, the three checks run on **three helper threads at once**, so they finish in about **3 seconds instead of 9**.

### ✨ Shortcut: `asyncio.to_thread` (Python 3.9+)

```python
result = await asyncio.to_thread(check_stock, "Masala Chai")
```

It does the same job with less code and uses a default thread pool. Create your own `ThreadPoolExecutor` only when you need to control the number of threads (`max_workers`).

---

## 5️⃣ `05_async_process.py`: CPU Work from Async Code

```python
def encrypt(data):
    return f"{data[::-1]}"

async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, encrypt, "credit_card_1234")
        print(result)          # 4321_drac_tiderc

if __name__ == "__main__":
    asyncio.run(main())
```

This is the same pattern as file 04, but with `ProcessPoolExecutor` instead of `ThreadPoolExecutor`.

🍵 **Chai shop version:** a thread is a helper in **your** kitchen, sharing your one stove knob (the GIL). A process is a **second kitchen next door** with its own stove. Heavy cooking (CPU work) goes next door so it doesn't hold up your kitchen.

| | `ThreadPoolExecutor` | `ProcessPoolExecutor` |
|---|---|---|
| Best for | Blocking **I/O** (waiting) | Heavy **CPU** work (computing) |
| GIL | Shared, so threads take turns computing | Each process has its own, so truly parallel |
| Startup cost | Cheap | Expensive (starts new Python programs) |

📌 **Things to know:**
- `if __name__ == "__main__":` is **required**, because each new process re-imports your file (folder 15 explains this).
- The function and its arguments are **copied (pickled)** to the other process, so the function must be defined at the top level of the file, not inside another function or as a `lambda`.
- Reversing a short string is a toy stand-in for real CPU work like hashing or image processing. For work this small, starting a process costs more time than the work itself. Use processes when the work is genuinely heavy.

---

## 6️⃣ `06_bgworker.py`: A Background Thread Beside the Event Loop

```python
def background_worker():
    while True:
        time.sleep(1)
        print("Logging the system Health!")

async def fetch_order():
    await asyncio.sleep(3)
    print("Order fetched!")

thread = threading.Thread(target=background_worker, daemon=True)
thread.start()
asyncio.run(fetch_order())
```

**Output (roughly):**
```
Logging the system Health!
Logging the system Health!
Order fetched!
```

- The **thread** logs system health every second, forever.
- Meanwhile the **event loop** (on the main thread) fetches the order.
- Once `fetch_order` finishes, the main program ends, and because the logger is a **daemon** thread, it's stopped automatically. 🧹

🍵 **Chai shop version:** a watchman walks around checking the shop while the chai wala serves. When the shop closes, the watchman goes home too.

⚠️ If you uncomment `thread.join()`, the program **never ends**: `join()` waits for a loop that never finishes.

---

## 7️⃣ `07_daemon.py` vs 8️⃣ `08_non-daemon.py`: Who Keeps the Lights On?

Both files start the same never-ending "monitor tea temperature" thread. The only difference is one argument:

```python
threading.Thread(target=monitor_tea_temp, daemon=True).start()   # 07
threading.Thread(target=monitor_tea_temp).start()                # 08
```

| | Daemon thread (`daemon=True`) | Non-daemon thread (default) |
|---|---|---|
| When main code ends | Thread is **stopped** right away | Python **waits** for the thread to finish |
| `07` / `08` result | Prints and exits immediately ✅ | Runs **forever**, so press `Ctrl+C` to stop 🔁 |
| Good for | Loggers, monitors, heartbeats | Work that **must** finish: saving files, writing to a database |

🍵 **Chai shop version:**
- A **daemon** is the radio playing in the background. When the shop closes, it's switched off mid-song. Nobody minds.
- A **non-daemon** is a chai still brewing. The shop **can't close** until it's served.

⚠️ Daemon threads are stopped **suddenly**, with no cleanup. Never give a daemon thread work that must finish, like saving a file, or it may be left half-written.

---

## 9️⃣ `09_race_condition.py`: Lost Updates

```python
chai_stock = 0

def restore():
    global chai_stock
    for _ in range(100000):
        chai_stock += 1          # ⚠️ read → add → write

threads = [threading.Thread(target=restore) for _ in range(3)]
```

3 threads × 100,000 should give **300,000**. But `chai_stock += 1` is three steps, and a thread can be paused between them:

```
Thread A reads 10
Thread B reads 10      ← both saw 10
Thread A writes 11
Thread B writes 11     ← one restock is LOST 😱
```

🍵 **Chai shop version:** two staff members both look at the stock register, both see "10", and both write "11". One delivery vanishes from the books.

🧪 **"But I always get 300,000!"** On recent Python versions you often will, because Python switches threads less often, so the gap rarely gets hit. That's what makes race conditions dangerous: the code **looks** correct in testing and then fails under real load. Code that works only by luck is still a bug.

✅ **The fix: a lock**, so only one thread updates the stock at a time:

```python
lock = threading.Lock()

def restore():
    global chai_stock
    for _ in range(100000):
        with lock:
            chai_stock += 1
```

---

## 🔟 `10_deadlock.py`: Waiting on Each Other Forever

```python
def task1():
    with lock_a:             # holds A...
        with lock_b:         # ...waits for B
            ...

def task2():
    with lock_b:             # holds B...
        with lock_a:         # ...waits for A
            ...
```

**Output:**
```
Task 1 acquired lock a
Task 2 acquired lock b
█                          ← stuck forever, press Ctrl+C
```

| Time | Task 1 | Task 2 |
|---|---|---|
| 1 | Takes 🔑 **A** | Takes 🔑 **B** |
| 2 | Wants B... waits ⏳ | Wants A... waits ⏳ |
| 3 | Still waiting 💀 | Still waiting 💀 |

🍵 **Chai shop version:** one barista grabs the **milk** and waits for the **sugar**. The other grabs the **sugar** and waits for the **milk**. Neither will let go, so no chai is ever made.

The deadlock depends on timing, so it can occasionally finish normally. It hangs whenever both tasks grab their first lock before either grabs its second.

✅ **The fix: always take locks in the same order.**

```python
def task2():
    with lock_a:             # same order as task1: A first, then B
        with lock_b:
            print("Task 2 acquired both locks")
```

Now whoever gets A first also gets B, finishes, and releases both. The other task simply waits its turn.

Other ways to avoid deadlocks:
- Use **one lock** for the related data instead of two.
- Use `lock.acquire(timeout=2)`, which gives up after 2 seconds instead of waiting forever.
- Hold locks for as **short** a time as possible.

---

## 🗺️ Cheat Sheet: Which Tool When?

| Your task is... | Example | Use this |
|---|---|---|
| 🌐 I/O-bound, async library available | `aiohttp`, `asyncpg`, `asyncio.sleep` | Plain `async` / `await` + `gather` |
| 🧱 I/O-bound, **blocking** library only | `requests`, `sqlite3`, file I/O | `asyncio.to_thread` / `ThreadPoolExecutor` |
| 🔥 CPU-bound (heavy computation) | image processing, big math | `ProcessPoolExecutor` (threads won't help, because of the GIL) |

```python
# CPU-heavy work: same pattern, different pool
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor() as pool:
    result = await loop.run_in_executor(pool, heavy_function, data)
```

---

## ⚠️ Common Mistakes

1. **Calling `time.sleep()` inside `async def`**: it freezes the whole loop. Use `await asyncio.sleep()`.
2. **Forgetting `await`**: `brew("tea")` without `await` never runs, and Python warns *"coroutine was never awaited"*.
3. **Using `requests` in async code**: switch to `aiohttp` or wrap the call in `asyncio.to_thread`.
4. **Expecting async to speed up CPU work**: async helps with *waiting*, not *computing*. Use processes for heavy computation.
5. **`await`-ing in a loop when you meant to run things together**:
   ```python
   for t in teas: await brew(t)               # 🐢 one after another
   await asyncio.gather(*(brew(t) for t in teas))  # ⚡ all together
   ```
6. **Giving a daemon thread important work**: it's stopped suddenly when the program ends, with no cleanup.
7. **A non-daemon thread with an endless loop**: the program never exits.
8. **Updating shared data from threads without a lock**: it may pass every test and still lose updates in real use.
9. **Taking locks in different orders in different threads**: a deadlock waiting to happen.

---

## 🎯 Key Takeaways

- **Async = one thread, many tasks**, which switch at every `await`.
- It shines for **I/O-bound** work: network calls, databases, files.
- **Never block the event loop.** If you have to call blocking code, send it to a thread.
- `gather()` is what turns "one after another" into "all at once".
- Threads are for **blocking I/O**; processes are for **CPU-heavy** work.
- **Daemon** threads are for background helpers that are fine to stop at any moment; **non-daemon** threads are for work that must finish.
- Shared data needs a **lock**, and multiple locks must always be taken in the **same order**.

> ☕ *A good chai wala never waits by the stove. Neither should your event loop.*

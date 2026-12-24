# ☕ Generators: Chai Served One Cup at a Time

> **The idea in one line:** a generator is a function that **yields** values one at a time and **pauses** in between, instead of making everything at once and handing it all over.

---

## 📂 What's in This Folder

| File | Concept |
|---|---|
| `01_basics.py` | `yield` vs `return`, `next()`, `StopIteration` |
| `02_infinte_gen.py` | Infinite generators: endless refills |
| `03_send_generators.py` | `send()`: pass values *into* a generator |
| `04_close_generator.py` | `yield from` (chaining) and `close()` (cleanup) |
| `normal_vs_generator.excalidraw` | 🎨 Normal function vs generator: control flow and memory |
| `generator_flow.excalidraw` | 🎨 Step by step: how `next()` passes control back and forth |

---

## 🧠 The Mental Model: Return vs Yield

```python
def chai_list():                      # NORMAL FUNCTION
    return ["Cup 1", "Cup 2", "Cup 3"]

def serve_chai():                     # GENERATOR
    yield "Masala Tea: Cup 1"
    yield "Ginger Tea: Cup 2"
    yield "Elaichi Tea: Cup 3"
```

| | `return` (normal function) | `yield` (generator) |
|---|---|---|
| Calling it | Runs the **whole body** right away | Runs **nothing**. Gives back a paused generator object |
| Gives back | **Everything at once** | **One value per `next()`** |
| After giving | The function ends and its state is gone | The function **pauses** and its state is frozen |
| Memory for 1 million cups | 1 million in memory 😬 | About 1 in memory 😎 |

🍵 **Chai shop version:**
- **Normal function:** the chai wala makes **all 100 cups** at 6 AM and lines them up. Most go cold, and you need a huge counter.
- **Generator:** he makes **one cup each time** a customer arrives. It's always fresh, and he only needs a tiny counter.

### Why use generators?
- 💾 **Save memory**: only the current value exists.
- ⏳ **You don't need all the results right away**: compute them when they're asked for.
- 🦥 **Lazy evaluation**: if you stop early, the rest is never computed.

---

## ▶️ 1. The Basics (`01_basics.py`)

```python
def get_chai_gen():
    yield "Cup 1"
    yield "Cup 2"
    yield "Cup 3"

chai = get_chai_gen()     # 🎁 a generator object; nothing has run yet!
next(chai)                # 'Cup 1'   runs until the 1st yield, then pauses
next(chai)                # 'Cup 2'   continues, runs to the 2nd yield, pauses
next(chai)                # 'Cup 3'
next(chai)                # 💥 StopIteration (no more yields)
```

### 🏓 The ping-pong (see `generator_flow.excalidraw`)

```
 CALLER                         GENERATOR
 stall = serve_chai()  ──────►  ⏸ created, paused before line 1
 next(stall) #1        ──────►  ▶ runs to yield "Masala"
            ◄──────────────────  hands back "Masala", ⏸ pauses
 next(stall) #2        ──────►  ▶ resumes, runs to yield "Ginger"
            ◄──────────────────  hands back "Ginger", ⏸ pauses
 ...
 next(stall) #4        ──────►  no more yields → StopIteration
 for loop catches it → stops ✅
```

A `for` loop does all of this for you:
```python
for chai in serve_chai():
    print(chai)           # no StopIteration error; for catches it
```

(This is the iteration protocol from `04_iteration_tool`. A generator is an iterator you write with `yield`.)

---

## ♾️ 2. Infinite Generators (`02_infinte_gen.py`)

```python
def infinite_chai():
    count = 1
    while True:                       # 😱 a never-ending loop...
        yield f"Refill #{count}"      # ...but it pauses here every time
        count += 1

refill = infinite_chai()
user2  = infinite_chai()

for _ in range(5): print(next(refill))   # Refill #1 ... #5
for _ in range(7): print(next(user2))    # Refill #1 ... #7  ← its own count!
```

- `while True` is **safe** here, because the generator only runs when you ask for the next value.
- Each generator object keeps its **own state**. `refill` and `user2` count separately.

🌍 **Real uses:** streams and real-time systems, like live sensor readings, log tailing, ID generators, and paginated API results.

⚠️ Never do `list(infinite_chai())`. It tries to collect infinitely many values and freezes.

---

## 📨 3. Sending Values In: `send()` (`03_send_generators.py`)

So far, generators only **gave** values. With `send()`, they can also **receive** them.

```python
def chai_customer():
    print("Welcome! What chai would you like?")
    order = yield                     # ⏸ wait here for a value
    while True:
        print(f"Preparing: {order}")
        order = yield                 # ⏸ wait for the next order

stall = chai_customer()
next(stall)                  # 🔑 "prime" it: run up to the first yield
stall.send("Masala Chai")    # Preparing: Masala Chai
stall.send("Ginger Tea")     # Preparing: Ginger Tea
```

| Expression | Meaning |
|---|---|
| `yield value` | Hand a value **out** |
| `x = yield` | Wait for a value to come **in** through `send()` |

🔑 **You must call `next()` first** (or `send(None)`). The generator has to be paused **at** a `yield` before it can receive anything. Otherwise you get `TypeError: can't send non-None value to a just-started generator`.

🍵 The stall opens (`next`), then waits at the counter. Each `send()` is a customer calling out their order.

---

## 🔗 4. `yield from`: Chaining Generators (`04_close_generator.py`)

```python
def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"

def imported_chai():
    yield "Matcha"
    yield "Oolong"

def full_chai():
    yield from local_chai()       # pass on everything from local_chai
    yield from imported_chai()    # then everything from imported_chai

list(full_chai())   # ['Masala Chai', 'Ginger Chai', 'Matcha', 'Oolong']
```

`yield from x` is shorthand for:
```python
for item in x:
    yield item
```

🍵 One menu that combines the local stall and the imported tea counter.

---

## 🛑 5. Closing a Generator: `close()`

```python
def chai_stall():
    try:
        while True:
            order = yield "Waiting for chai order"
    except GeneratorExit:
        print("Stall closed, no more chai")

stall = chai_stall()
next(stall)       # 'Waiting for chai order'
stall.close()     # → Stall closed, no more chai
```

- `close()` raises **`GeneratorExit`** inside the generator, at the paused `yield`.
- Use it to **clean up**: close files, release connections.
- For cleanup that must always happen, `try` / `finally` is even better.

⚠️ The file uses a bare `except:`. It works, but it catches *everything*. Writing `except GeneratorExit:` makes it clear what you're expecting and won't hide other bugs.

---

## 🧰 Generator Methods at a Glance

| Method | What it does |
|---|---|
| `next(gen)` | Run to the next `yield` and get its value |
| `gen.send(value)` | Resume, and make `value` the result of the paused `yield` |
| `gen.close()` | Stop the generator (raises `GeneratorExit` inside it) |
| `gen.throw(Error)` | Raise an error inside the generator, at the paused `yield` |

---

## 🌍 Real-World Generator Patterns

```python
# Read a huge file without loading it all
def read_logs(path):
    with open(path) as f:
        for line in f:
            if "ERROR" in line:
                yield line

# A pipeline: each step is lazy
lines  = read_logs("app.log")
errors = (l.strip() for l in lines)
first5 = [next(errors) for _ in range(5)]   # only reads as much as needed!
```

```python
# Paginated API: fetch the next page only when it's needed
def all_users():
    page = 1
    while True:
        data = fetch_page(page)
        if not data:
            return                # ends the generator → StopIteration
        yield from data
        page += 1
```

---

## ⚠️ Common Mistakes

1. **Expecting the function body to run when called**: `serve_chai()` only *creates* the generator.
2. **Looping over a generator twice**: it's used up after the first pass. Create a new one.
3. **`send()` before priming**: call `next(gen)` first.
4. **`list()` on an infinite generator**: it freezes forever.
5. **A bare `except:` around a `yield`**: it hides real errors. Catch `GeneratorExit` specifically.

---

## 🎯 Key Takeaways

- `yield` **pauses** a function and hands out a value. `next()` **resumes** it.
- Calling a generator function runs **nothing**. It returns a generator object.
- Local state is **frozen** while paused, so the generator continues exactly where it left off.
- Only **one value** exists at a time, which saves memory (lazy evaluation).
- `send()` passes values in, `yield from` chains generators, and `close()` stops and cleans up.

> ☕ *Fresh chai, one cup at a time. Never cold, never wasted.*

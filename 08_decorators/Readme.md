# 🎁 Decorators: Gift-Wrapping Your Functions

> **The idea in one line:** a decorator is a **wrapper around a function**. It adds extra behaviour (timing, logging, caching) **without touching the function's own code**.

---

## 📂 What's in This Folder

| File | Problem | What you learn |
|---|---|---|
| `01_solution.py` | Time how long a function takes | The basic wrapper pattern, `*args` / `**kwargs` |
| `02_solution.py` | Log the function name and its arguments | Inspecting `func.__name__` and the arguments |
| `03_solution.py` | Cache the results | A closure that keeps state between calls |
| `questons.md` | The three problems above | |

**Before you start, you should know:** functions as values (`05_function`), `*args` / `**kwargs` (`05_function`) and closures (`06_Scope`).

---

## 🧠 The Mental Model

🍵 **Chai shop version:** your chai is the function. A decorator is the **takeaway packaging**. The chai inside is exactly the same, but now it comes with a lid, a sleeve and a receipt.

```
 call ──►  ┌─ wrapper ───────────────────┐
           │  ⏱️ before: start the timer  │
           │  ☕ func(*args, **kwargs)    │  ← the original function, unchanged
           │  ⏱️ after: stop the timer    │
           └─────────────────────────────┘ ──► result
```

---

## 🔑 Three Facts That Make Decorators Work

**1. Functions are values.** You can pass them around like any other variable.
```python
def hello(): return "hi"
greet = hello          # no () → the function itself
greet()                # 'hi'
```

**2. A function can return another function.**
```python
def outer():
    def inner(): return "from inner"
    return inner       # not inner()
```

**3. The inner function remembers the outer function's variables** (that's a closure, from `06_Scope`).

Put these together and you have a decorator.

---

## 🧩 The Pattern

```python
def timer(func):                          # 1️⃣ receive the original function
    def wrapper(*args, **kwargs):         # 2️⃣ accept ANY arguments
        start = time.time()
        result = func(*args, **kwargs)    # 3️⃣ call the original
        end = time.time()
        print(f"{func.__name__} ran in {end - start:.2f}s")
        return result                     # 4️⃣ pass its result back
    return wrapper                        # 5️⃣ return the wrapper

@timer
def example(n):
    time.sleep(n)
```

### ✨ The `@` is just a shortcut

```python
@timer
def example(n): ...
```
is **exactly the same as**:
```python
def example(n): ...
example = timer(example)     # replace example with the wrapped version
```

---

## ⏱️ `01_solution.py`: The Timer

```python
example(2)
# example function ran in 2.00 time.
```

- `*args, **kwargs` lets the **same** decorator wrap **any** function, whatever its arguments.
- `return result` is important. Without it, the decorated function always returns `None`.

---

## 🐞 `02_solution.py`: The Debugger

```python
def debug(func):
    def wrapper(*args, **kwargs):
        args_value = ', '.join(str(a) for a in args)
        kwargs_value = ', '.join(f"{k} - {v}" for k, v in kwargs.items())
        print(f"calling {func.__name__} with arg {args_value} and {kwargs_value}")
        return func(*args, **kwargs)
    return wrapper

@debug
def greeting(name, greeting="Hello!"): ...

greeting("Jeet", greeting="Hanji")
# calling greeting with arg Jeet and greeting - Hanji
```

🔍 The decorator can **see** every argument before the real function runs. That's perfect for logging, input validation or permission checks.

---

## 🗄️ `03_solution.py`: The Cache (Memoization)

```python
def cache(func):
    cache_value = {}                       # 🧠 lives as long as the wrapper does
    def wrapper(*args):
        if args in cache_value:            # seen these arguments before?
            return cache_value[args]       # ⚡ instant answer
        result = func(*args)               # 🐢 compute it once
        cache_value[args] = result
        return result
    return wrapper

@cache
def long_long_value(a, b):
    time.sleep(4)
    return a + b
```

| Call | What happens | Time |
|---|---|---|
| `long_long_value(2, 3)` | Not in the cache → computed | 🐢 4s |
| `long_long_value(2, 3)` | Found in the cache | ⚡ instant |
| `long_long_value(2, 9)` | New arguments → computed | 🐢 4s |

🍵 The first customer who orders "2 sugar, 3 milk" waits while you make it. You **write the recipe on the wall**, and the next person with the same order gets it immediately.

💡 `args` works as a dictionary key because it's a **tuple**, and tuples are immutable. That also means this cache **can't** handle list arguments.

✨ **Python has this built in:**
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def long_long_value(a, b): ...
```

---

## 🏷️ Pro Tip: `functools.wraps`

Without it, the decorated function **loses its identity**:

```python
@timer
def example(n): ...
example.__name__     # 'wrapper'  😕
```

✅ Fix:
```python
from functools import wraps

def timer(func):
    @wraps(func)                 # copy func's name, docstring and more onto wrapper
    def wrapper(*args, **kwargs):
        ...
    return wrapper

example.__name__     # 'example'  ✅
```

Always use `@wraps` in real code. Debuggers, logs and documentation tools rely on the function's real name.

---

## 🌍 Where You'll See Decorators in Real Life

| Decorator | Where | What it does |
|---|---|---|
| `@property`, `@staticmethod` | Plain Python (`07_oops`) | Change how a method behaves |
| `@lru_cache` | `functools` | Memoization |
| `@app.get("/users")` | FastAPI / Flask | Connect a URL to a function |
| `@login_required` | Django | Block users who aren't logged in |
| `@pytest.fixture` | pytest | Set up test data |
| `@dataclass` | `dataclasses` | Generate `__init__` and other methods automatically |

---

## ⚠️ Common Mistakes

1. **Forgetting `return result`**: the decorated function always returns `None`.
2. **Forgetting `return wrapper`**: the decorator returns `None`, so calling the function crashes.
3. **`return wrapper()` instead of `return wrapper`**: it runs immediately, at decoration time.
4. **A wrapper without `*args, **kwargs`**: it breaks for functions that take arguments.
5. **No `@wraps`**: every decorated function reports its name as `wrapper`.

---

## 🎯 Key Takeaways

- A decorator = **a function that takes a function and returns a wrapped version of it**.
- `@decorator` is shorthand for `func = decorator(func)`.
- Use `*args, **kwargs` so it works with any function, and always `return` the result.
- Closures let decorators **remember state**, like a cache.
- Use `functools.wraps` to keep the original function's name and docstring.

> 🎁 *Same chai inside, better packaging outside. That's a decorator.*

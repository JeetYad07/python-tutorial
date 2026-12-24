# ☕ Functions: Your Chai Recipes

> **The idea in one line:** a function is a **recipe card**. Write it once, give it ingredients (arguments), and it gives you back a chai (the return value) every time.

---

## 🧠 The Mental Model

```python
def make_chai(flavour, sugar=1):     # recipe name + ingredients
    return f"{flavour} chai, {sugar} spoon sugar"   # what you hand back

make_chai("Masala")                  # 'Masala chai, 1 spoon sugar'
make_chai("Ginger", sugar=2)         # 'Ginger chai, 2 spoon sugar'
```

| Term | Meaning | Chai shop version |
|---|---|---|
| **Parameter** | The name in the `def` line (`flavour`) | The blank on the recipe card |
| **Argument** | The actual value you pass (`"Masala"`) | The actual ingredient you put in |
| **`return`** | Sends a value back to the caller | Handing over the cup |

⚠️ `print` ≠ `return`. `print` only **shows** a value on screen. `return` **hands it back** so you can store it or use it. A function without `return` gives back `None`.

---

## 📂 Practice Problems (see `question.md`)

| File | Problem | Concept |
|---|---|---|
| `01_solution.py` | Square a number | Basic `def` + `return` |
| `02_solution.py` | Sum of two numbers | Multiple parameters |
| `03_solution.py` | Multiply numbers **or** strings | Polymorphism (duck typing) |
| `04_solution.py` | Area + circumference of a circle | Returning multiple values |
| `05_solution.py` | Greet with a default name | Default parameters |
| `06_solution.py` | Cube with a lambda | `lambda`, `map`, `filter`, `reduce` |
| `07_solution.py` | Sum any number of values | `*args` |
| `08_solution.py` | Print any keyword arguments | `**kwargs` |
| `09_solution.py` | Even numbers up to a limit | Generator with `yield` |
| `10_solution.py` | Factorial | Recursion |

---

## 🦆 Polymorphism: One Recipe, Many Ingredients (`03`)

```python
def multiply(p1, p2):
    return p1 * p2

multiply(3, 4)      # 12
multiply('h', 3)    # 'hhh'
multiply(3, 'h')    # 'hhh'
```

Python doesn't check **types**. It just checks whether `*` works for those values. This is called **duck typing**: *"If it walks like a duck and quacks like a duck, it's a duck."*

---

## 📦 Returning Multiple Values (`04`)

```python
def circle_stats(radius):
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference          # actually returns ONE tuple

a, c = circle_stats(4)                  # unpacking the tuple
```

🍵 It's like handing over a **tray** with two cups on it. It's still one thing being returned (a tuple), which you split into two.

---

## 🎛️ Default Parameters (`05`)

```python
def greet(name="Jeet"):
    return "Hello, " + name + "!"

greet()          # 'Hello, Jeet!'
greet("Heera")   # 'Hello, Heera!'
```

⚠️ Never use a **mutable** default value like `[]` or `{}`. See `01_basics/mutable_default_args.py` for why.

---

## ⚡ Lambda: A Recipe Written on a Napkin (`06`)

```python
cube = lambda x: x ** 3
add  = lambda x, y: x + y
```

A lambda is a **tiny, nameless, one-expression** function. It's most useful when passed straight into another function:

```python
nums = [1, 2, 3, 4]

list(map(lambda x: x * 2, nums))          # [2, 4, 6, 8]     transform each item
list(filter(lambda x: x % 2 != 0, nums))  # [1, 3]           keep the matches
reduce(lambda a, b: a + b, nums)          # 10               combine into one
```

| Tool | Chai shop version |
|---|---|
| `map` | Add sugar to **every** cup |
| `filter` | Keep only the **masala** cups |
| `reduce` | Pour everything into **one** big pot |

💡 A comprehension is usually more readable than `map` or `filter`: `[x * 2 for x in nums]`. See `13_Comprehension`.

---

## 🌟 `*args` and `**kwargs`: Any Number of Ingredients (`07`, `08`)

```python
def sum_all(*args):            # args is a TUPLE
    return sum(args)

sum_all(1, 2, 3)               # 6
sum_all(1, 2, 3, 4, 5, 6)      # 21
```

```python
def print_kwargs(**kwargs):    # kwargs is a DICT
    for key, value in kwargs.items():
        print(f"{key} - {value}")

print_kwargs(name="Shaktiman", power="Lazer", enemy="Dr. Jhakal")
```

| Syntax | Collects | Into a |
|---|---|---|
| `*args` | Extra **positional** arguments | `tuple` |
| `**kwargs` | Extra **keyword** (`name=value`) arguments | `dict` |

🧠 In `08_solution.py` you saw a fixed `def f(name, power)` crash with `missing 1 required positional argument`. `**kwargs` accepts **whatever arrives**. This is exactly how decorators wrap any function (see `08_decorators`).

The order rule: `def f(normal, *args, default=1, **kwargs)`

---

## 🔁 Generators with `yield` (`09`)

```python
def even_generator(limit):
    for i in range(2, limit + 1, 2):
        yield i                # hand over one value, then pause

for num in even_generator(10):
    print(num)                 # 2 4 6 8 10
```

| `return` a list | `yield` values |
|---|---|
| Builds **all** the values in memory first | Makes **one value at a time**, only when asked |
| The function ends | The function **pauses** and continues on the next request |

Generators get a full folder: `14_Generators`.

---

## 🪞 Recursion: A Function That Calls Itself (`10`)

```python
def factorial(n):
    if n == 0:                 # 🛑 base case: the exit
        return 1
    return n * factorial(n - 1)   # 🔁 smaller version of the same problem
```

```
factorial(3)
= 3 * factorial(2)
= 3 * 2 * factorial(1)
= 3 * 2 * 1 * factorial(0)
= 3 * 2 * 1 * 1 = 6
```

🧠 **"Think about the exit strategy first."** Every recursive function needs:
1. A **base case** that stops the recursion.
2. A step that moves **closer** to that base case.

Leave out the base case and you get a `RecursionError` (Python's limit is about 1000 calls deep).

---

## ⚠️ Common Mistakes

1. **`print` instead of `return`**: the caller gets `None`.
2. **Calling without parentheses**: `greet` is the function itself; `greet()` actually runs it.
3. **Mutable default arguments**: `def f(x=[])` shares one list across all calls.
4. **No base case in recursion**: you get a `RecursionError`.
5. **Long, complicated lambdas**: if it doesn't fit comfortably on one line, use `def`.

---

## 🎯 Key Takeaways

- A function = a reusable recipe: **parameters in, `return` value out**.
- Return several values as a tuple and **unpack** them.
- `*args` → a tuple of extra positional arguments. `**kwargs` → a dict of extra keyword arguments.
- `lambda` is for tiny throwaway functions, usually passed to `map`, `filter` or `sorted`.
- `yield` makes a generator: lazy, one value at a time.
- Recursion needs a **base case** first.

> ☕ *Write the recipe once, and brew it a thousand times.*

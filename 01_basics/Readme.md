# ☕ Python Basics: Setting Up the Chai Stall

> **The idea in one line:** before you can run a chai shop, you need to know your ingredients. Here those are strings, lists, tuples, dictionaries, and how Python stores them in memory.

---

## 📂 What's in This Folder

| File | Topic | What you learn |
|---|---|---|
| `hello_chai.py` | First program | `print()`, variables, your first function |
| `chai.py` | Modules | Importing a function from another file |
| `strings.py` | Strings | Slicing, `upper()`, `split()`, `join()`, `format()` |
| `list.py` | Lists | Indexing, slicing, `append`, `insert`, `pop`, `copy` |
| `tuple.py` | Tuples | Immutable sequences, unpacking |
| `dictionary.py` | Dictionaries | Key → value, `.get()`, `.items()`, nested dicts |
| `numbersPractice.py` | Numbers practice | `%`, `//`, digit tricks, temperature conversion |
| `mutable_default_args.py` | A famous gotcha | Why `def f(x=[])` is a bug |
| `type_hint.py` | Type hints | `int`, `str`, `list[str]`, and Pydantic validation |
| `datatypes.md` | Notes | All core data types at a glance |
| `mutableandimmutable.md` | Notes | Variables are **labels**, not boxes |
| `pythonInnerworking.md` | Notes | Source → bytecode → Python VM |

---

## ⚙️ How Python Runs Your Code (`pythonInnerworking.md`)

```
chai.py  ──compile──►  bytecode (.pyc)  ──run──►  Python Virtual Machine
```

1. Your code is **compiled to bytecode**, a low-level set of instructions that works on any platform. It's not machine code.
2. Bytecode for **imported** files is cached in `__pycache__/` as files like `hello_chai.cpython-313.pyc`, so the next import is faster.
3. The file you run directly (the top-level script) is **not** cached.
4. The **Python VM** (the interpreter) loops over the bytecode and runs it.

🍵 **Chai shop version:** your recipe (source code) is translated into a step-by-step card (bytecode) that any chai wala (VM) in any city can follow.

CPython is the standard version of Python. Others exist, such as PyPy, Jython and IronPython.

---

## 🏷️ Variables Are Labels, Not Boxes (`mutableandimmutable.md`)

In Python, a variable doesn't **hold** a value. It **points to** one.

```python
username = "Jeet"    # username ──► "Jeet"
username = "Yadav"   # username ──► "Yadav"   ("Jeet" is untouched)
```

Strings are immutable, so how did the value change? **The string didn't change. The label moved** to a new string.

| Immutable 🔒 (can't change in place) | Mutable ✏️ (can change in place) |
|---|---|
| `int`, `float`, `bool` | `list` |
| `str` | `dict` |
| `tuple` | `set` |
| `frozenset`, `bytes` | `bytearray` |

### ⚠️ The shared-label trap

```python
list_one = [1, 2, 3]
list_two = list_one        # two labels, ONE list
list_one[0] = 35
print(list_two)            # [35, 2, 3]  😱
```

✅ To get a real, separate copy:
```python
list_two = list_one.copy()
```

---

## 🧵 Strings (`strings.py`)

```python
chai = "lemon tea, ginger tea, mint tea"

chai[0]            # 'l'
chai[0:5]          # 'lemon'       (the end index is NOT included)
chai[2:6:2]        # 'mn'          (start:stop:step)
chai.upper()       # 'LEMON TEA, ...'
chai.split(", ")   # ['lemon tea', 'ginger tea', 'mint tea']
chai.count("tea")  # 3
", ".join(["Lemon", "Masala"])   # 'Lemon, Masala'
```

| Want to... | Use |
|---|---|
| Fill values into text | `f"{qty} cups of {chai}"` (easiest) or `"{} cups".format(qty)` |
| Remove spaces at the start and end | `.strip()` |
| Find a position | `.find("n")` returns `-1` if not found |
| Replace | `.replace("lemon", "ginger")` |

💡 String methods **return a new string**, because strings are immutable. `chai.upper()` doesn't change `chai`.

---

## 📋 Lists (`list.py`)

```python
teas = ["Black", "Green", "Oolong", "Ginger"]

teas[1] = "Masala"         # change an item
teas[-1]                   # 'Ginger'  (negative index counts from the end)
teas.append("Lemon")       # add to the end
teas.insert(1, "Masala")   # add at position 1, shifting the others right
teas.pop()                 # remove and return the last item
teas[1:3] = []             # delete a slice
"Masala" in teas           # True / False
```

🍵 A list is your **order board**: it keeps order, allows duplicates, and you can rub out and rewrite entries.

---

## 📦 Tuples (`tuple.py`)

```python
tea = ("Ginger", "Lemon", "Masala")
tea[0]                     # 'Ginger'
tea[1] = "Black"           # ❌ TypeError: tuples can't be changed

ginger, lemon, masala = tea   # ✨ unpacking (like destructuring in JS)
```

🍵 A tuple is the **printed menu card**: it's fixed, and nobody scribbles on it.

Use a tuple when the data **shouldn't change**, like coordinates `(x, y)`, RGB colours, or several values returned from a function.

---

## 📖 Dictionaries (`dictionary.py`)

```python
chai_types = {"Masala": "Spice", "Ginger": "Zesty", "Green": "Fresh"}

chai_types["Masala"]           # 'Spice'
chai_types.get("Tulsi")        # None  (no crash!)
chai_types["Earl Grey"] = "Citrus"   # add or update
chai_types.pop("Masala")       # remove by key
del chai_types["Green"]        # remove by key

for key, value in chai_types.items():
    print(key, value)
```

| `d["key"]` | `d.get("key")` |
|---|---|
| ❌ `KeyError` if the key is missing | ✅ Returns `None` (or a default: `d.get("key", 0)`) |

**Nested dictionaries** let you look up a value inside another dictionary:
```python
tea_shop = {"chai": {"Masala": "Spicy"}, "tea": {"Green": "Mild"}}
tea_shop["chai"]["Masala"]     # 'Spicy'
```

**Quick builders:**
```python
dict.fromkeys(["Masala", "Ginger"], "Delicious")  # {'Masala': 'Delicious', 'Ginger': 'Delicious'}
{x: x**2 for x in range(6)}                       # {0: 0, 1: 1, 2: 4, ...}
```

---

## 🔢 Number Tricks (`numbersPractice.py`)

| Operator | Meaning | Example |
|---|---|---|
| `/` | Division (always gives a float) | `7 / 2 → 3.5` |
| `//` | Floor division (drops the decimal part) | `7 // 2 → 3` |
| `%` | Remainder | `7 % 2 → 1` |
| `**` | Power | `2 ** 3 → 8` |

**The digit-peeling pattern** is used for reversing numbers and summing their digits:
```python
while n > 0:
    digit = n % 10     # take the last digit   (213 → 3)
    n = n // 10        # chop it off           (213 → 21)
```

🧠 Use `//`, not `/`. Plain `/` turns `n` into a float like `21.3`, and the loop goes wrong.

---

## 🪤 The Mutable Default Argument Trap (`mutable_default_args.py`)

```python
def add_item(item, item_list=[]):     # ❌ bug
    item_list.append(item)
    return item_list

add_item("a")   # ['a']
add_item("b")   # ['a', 'b']  😱  same list as last time!
```

**Why?** Default values are created **once**, when the function is defined, not on every call. Every call shares that same list.

✅ **The fix:** use `None` as the default and create a fresh list inside the function:
```python
def add_item(item, item_list=None):
    if item_list is None:
        item_list = []
    item_list.append(item)
    return item_list
```

🍵 **Chai shop version:** it's like reusing the **same cup** for every customer without washing it. The second customer gets the first one's leftovers.

---

## 🏷️ Type Hints & Pydantic (`type_hint.py`)

```python
def find_user(user_id: int) -> User | None: ...
```

Type hints are **notes for humans and editors**. Python itself **ignores** them at runtime.

**Pydantic** actually **enforces** them:
```python
class UserIn(BaseModel):
    name: str
    age: int

UserIn(name="Jeet", age="23")    # ✅ age is converted to the int 23
UserIn(name="Jeet", age="abs")   # ❌ ValidationError
```

> 🧠 **Memory hook:** *"Python ignores hints; Pydantic obeys them."*

---

## ⚠️ Common Mistakes

1. **`list_b = list_a`, expecting a copy**: you get two labels for one list. Use `.copy()`.
2. **Off-by-one slices**: `s[0:4]` gives 4 items (indexes 0–3), never index 4.
3. **`d["missing"]`**: crashes with `KeyError`. Use `.get()` when the key might not exist.
4. **Mutable default arguments**: `def f(x=[])` shares one list across calls.
5. **`/` when you wanted whole numbers**: use `//`.
6. **`&` instead of `and`**: `&` is a *bitwise* operator with different priority, so `n > 1 & n % 2 == 0` doesn't do what it looks like. Use `and` / `or` for conditions.

---

## 🎯 Key Takeaways

- Python compiles to **bytecode**, which runs on the **Python VM**.
- Variables are **labels pointing to objects**, not boxes holding values.
- **Immutable** types (str, int, tuple) can't change in place; **mutable** ones (list, dict, set) can.
- Lists are for ordered, changeable data. Tuples are for fixed data. Dicts are for looking things up by key.
- Never use a mutable value (`[]`, `{}`) as a default argument.

> ☕ *Know your ingredients before you brew. Every great chai starts with the basics.*

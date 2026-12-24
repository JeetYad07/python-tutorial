# ☕ Comprehensions: The Whole Menu in One Line

> **The idea in one line:** a comprehension builds a new list, set, dict or generator in **a single readable line**: *"give me X, for each item, if it matches."*

---

## 📂 What's in This Folder

| File | Type | Chai example |
|---|---|---|
| `01_list_compre.py` | List `[...]` | Pick out the iced teas from the menu |
| `02_set_compre.py` | Set `{...}` | Unique spices across all recipes (flattening) |
| `03_dict_compre.py` | Dict `{k: v ...}` | Convert prices from INR to USD |
| `04_generator_compre.py` | Generator `(...)` | Total cups sold on big days, using almost no memory |

---

## 🧠 The Mental Model

```python
[ expression   for item in iterable   if condition ]
   ↑ what to       ↑ where it             ↑ which ones
     keep            comes from             (optional)
```

🍵 **Chai shop version:** *"Give me **a cup of each tea** (expression), **for every tea on the menu** (loop), **if it's a cold one** (condition)."*

### From a loop to a comprehension

```python
# 🐢 the long way
iced_tea = []
for tea in menu:
    if "Iced" in tea:
        iced_tea.append(tea)

# ⚡ comprehension
iced_tea = [tea for tea in menu if "Iced" in tea]
```

The same logic, in **one line instead of four**.

---

## 🧺 The Four Types

| Type | Brackets | Result | Duplicates? |
|---|---|---|---|
| List | `[x for x in ...]` | `list` | ✅ Kept |
| Set | `{x for x in ...}` | `set` | ❌ Removed |
| Dict | `{k: v for ... in ...}` | `dict` | Keys are unique |
| Generator | `(x for x in ...)` | A generator (lazy) | ✅ Kept |

---

## 📋 1. List Comprehension (`01_list_compre.py`)

```python
menu = ["Lemon tea", "Ginger tea", "Iced Lemon tea", "Cold Black tea", "Cold Ginger Tea"]

iced_tea = [tea for tea in menu if "Iced" in tea]
# ['Iced Lemon tea']

cold_tea = [tea for tea in menu if "Cold" in tea]
# ['Cold Black tea', 'Cold Ginger Tea']
```

**Transforming** items instead of filtering them:
```python
[tea.upper() for tea in menu]          # shout every name
[len(tea) for tea in menu]             # length of each name
```

**if / else** (to transform every item) goes **before** the `for`:
```python
["❄️" if "Cold" in t else "🔥" for t in menu]
```

| Position | Purpose |
|---|---|
| `[x for x in items if cond]` | **Filter**: keep only some items |
| `[a if cond else b for x in items]` | **Transform**: every item stays, but it changes |

---

## 🧂 2. Set Comprehension (`02_set_compre.py`)

```python
recipes = {
    "Masala Chai": ["ginger", "cardamom", "clove"],
    "Elachi Chai": ["ginger", "milk"],
    "Spicy Chai":  ["ginger", "black pepper", "clove"],
}

unique_spices = {spice for ingredients in recipes.values() for spice in ingredients}
# {'ginger', 'cardamom', 'clove', 'milk', 'black pepper'}
```

### 🪆 Reading a nested comprehension

Read the `for`s **left to right, like nested loops**:
```python
for ingredients in recipes.values():      # 1st for: outer loop
    for spice in ingredients:             # 2nd for: inner loop
        unique_spices.add(spice)
```

`ginger` appears 3 times but is stored **once**, because sets remove duplicates. 🎯

💡 `{chai for chai in favourite_chais}`, which just copies a set, is the same as `set(favourite_chais)`. Comprehensions are most useful when you **transform or filter** at the same time.

---

## 💱 3. Dict Comprehension (`03_dict_compre.py`)

```python
tea_prices_inr = {"Masala Chai": 40, "Green Tea": 50, "Lemon Tea": 200}

tea_prices_usd = {tea: price / 80 for tea, price in tea_prices_inr.items()}
# {'Masala Chai': 0.5, 'Green Tea': 0.625, 'Lemon Tea': 2.5}
```

More recipes:
```python
{tea: round(p / 80, 2) for tea, p in prices.items()}     # rounded
{tea: p for tea, p in prices.items() if p < 100}         # only cheap teas
{v: k for k, v in prices.items()}                        # swap keys and values
```

---

## 🌊 4. Generator Comprehension (`04_generator_compre.py`)

```python
daily_sales = [5, 10, 12, 7, 3, 8, 9, 15]
total_cups = sum(sale for sale in daily_sales if sale > 5)
# 61
```

| `[ ... ]` list | `( ... )` generator |
|---|---|
| Builds **every** value in memory first | Makes **one value at a time**, when asked |
| Can be looped over many times | Used up after one pass |
| 1 million items → 1 million in memory 😬 | 1 million items → about 1 in memory 😎 |

🍵 A list comprehension fills **every cup at once** and lines them up on the counter. A generator pours **one cup at a time** as each customer arrives.

✨ When a generator is the only argument to a function, you can drop the extra brackets: `sum(x for x in data)`.

👉 How generators work in detail is covered next in `14_Generators`.

---

## 🌍 Where You'll Use These in Real Life

| Task | Example |
|---|---|
| **Filter** | `[u for u in users if u.is_active]` |
| **Transform** | `[price * 1.18 for price in prices]` (add GST) |
| **Flatten** | `[item for row in matrix for item in row]` |
| **Look up** | `{u.id: u for u in users}` (find a user by ID instantly) |
| **Deduplicate** | `{email.lower() for email in emails}` |
| **Aggregate** | `sum(o.total for o in orders)` |

---

## ⚖️ When NOT to Use a Comprehension

```python
# ❌ too clever: hard to read
result = [x * y for x in a if x > 0 for y in b if y % 2 == 0 if x != y]
```

- If it doesn't fit comfortably on **one line**, use a normal loop.
- If you need **side effects** (printing, saving to a database), use a normal loop. `[print(x) for x in items]` builds a useless list of `None`s.

---

## ⚠️ Common Mistakes

1. **`{}` is an empty dict, not an empty set**: use `set()` for an empty set.
2. **Putting `if/else` after the `for`**: a filter-only `if` goes after; `if/else` goes **before** the `for`.
3. **Looping over a generator twice**: the second pass gives nothing.
4. **Using a list where a generator would do**: `sum([x for x in huge])` builds the whole list for nothing.
5. **Nesting too deeply**: readability matters more than saving lines.

---

## 🎯 Key Takeaways

- Pattern: `[expression for item in iterable if condition]`.
- `[]` → list, `{}` → set, `{k: v}` → dict, `()` → generator.
- Several `for`s read **left to right, like nested loops**, which is handy for flattening.
- Use generator expressions to **save memory** on big data.
- Clear is better than clever. Use a normal loop when a comprehension gets complicated.

> ☕ *Why take four lines to pour a cup when one will do?*

# ☕ Conditionals: The Chai Wala's Decisions

> **The idea in one line:** every program has to make decisions, like *"Is the customer an adult? Is it Wednesday? Is the milk boiling?"*. `if`, `elif` and `else` are how Python decides.

---

## 🧠 The Mental Model

```python
if condition:          # check this first
    ...
elif other_condition:  # only checked if the one above was False
    ...
else:                  # runs if nothing above matched
    ...
```

🍵 **Chai shop version:** a customer walks in.
- *If* they want it spicy → Masala chai
- *Else if* they have a cold → Ginger chai
- *Else* → regular chai

Python checks the conditions **from top to bottom** and stops at the **first** one that's `True`. The rest are skipped.

---

## 📂 Practice Problems (see `question.md`)

| File | Problem | Concept practised |
|---|---|---|
| `01_solution.py` | Age group (Child / Teen / Adult / Senior) | `if`/`elif` chains, ordering |
| `02_solution.py` | Movie ticket price + Wednesday discount | Ternary expression, adjusting a value |
| `03_solution.py` | Grade calculator (A–F) | Top-down range checks |
| `04_solution.py` | Fruit ripeness by colour | Nested `if` |
| `05_solution.py` | Activity based on weather | Matching exact values |
| `06_solution.py` | Transport by distance | Chained comparisons `3 <= d <= 15` |
| `07_solution.py` | Coffee order with an extra shot | Boolean flags |
| `08_solution.py` | Password strength | `len()` in conditions |
| `09_solution.py` | Leap year | Combining `and` / `or` |
| `10_solution.py` | Pet food recommendation | Nested conditions with two inputs |

---

## 🪜 Pattern 1: Let the Order Do the Work (`01`, `03`)

In `01_solution.py` you wrote the same logic three ways. Each one is a step better than the last:

```python
# 1️⃣ Spelled out
elif age >= 13 and age <= 19:

# 2️⃣ Chained comparison
elif 13 <= age <= 19:

# 3️⃣ ✨ Let the order do the work
if age < 13:
    print("Child")
elif age < 20:        # we already know age >= 13 here!
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior")
```

💡 Each `elif` only runs if every check above it failed, so you **don't need to repeat the lower bound**. There's less to type and fewer places for a gap or overlap.

---

## ⚡ Pattern 2: The One-Line `if` (Ternary) (`02`)

```python
price = 12 if age >= 18 else 8

if day == "Wednesday":
    price -= 2
```

🍵 Work out the **base price first**, then **apply adjustments** one by one. That's cleaner than writing four branches for every combination of age and day.

Format: `value_if_true if condition else value_if_false`

---

## 🔗 Pattern 3: Combining Conditions (`09`)

```python
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
```

| Year | ÷ 4? | ÷ 100? | ÷ 400? | Leap? |
|---|---|---|---|---|
| 2004 | ✅ | ❌ | ❌ | ✅ |
| 1900 | ✅ | ✅ | ❌ | ❌ |
| 2000 | ✅ | ✅ | ✅ | ✅ |

| Operator | True when... |
|---|---|
| `and` | **both** sides are true |
| `or` | **at least one** side is true |
| `not` | flips true ↔ false |

---

## 🪆 Pattern 4: Nested Conditions (`04`, `10`)

```python
if fruit == "Banana":
    if color == "Green":
        condition = "Unripe"
    elif color == "Yellow":
        condition = "Ripe"
```

Use nesting when the second question **only makes sense** after the first. Colour rules depend on which fruit it is.

⚠️ **Order matters inside a chain.** In `10_solution.py`:
```python
elif age > 5:     # catches 6, 7, 8, 9...
    ...
elif age > 7:     # ❌ never reached: anything > 7 is already > 5
```
Always put the **most specific** (narrowest) check first:
```python
elif age > 7:
    food = "Senior Food"
elif age > 5:
    food = "Adult Food"
```

---

## 🛡️ Pattern 5: Always Have a Fallback

```python
weather = "Windy"
if weather == "Sunny":
    activity = "Go for a walk"
elif weather == "Rainy":
    activity = "Read a book"

print(activity)    # ❌ NameError: activity was never set!
```

✅ Add an `else` (or set a default value first):
```python
else:
    activity = "Stay in and drink chai ☕"
```

Files `04`, `05`, `06` and `10` all depend on the input matching one of the branches. Try them with an unexpected value and see what happens.

---

## 🆕 Bonus: `match` / `case` (Python 3.10+)

When you're comparing **one value** against many exact options:

```python
match weather:
    case "Sunny":
        activity = "Go for a walk"
    case "Rainy":
        activity = "Read a book"
    case "Snowy":
        activity = "Build a snowman"
    case _:                       # like else
        activity = "Drink chai"
```

You'll see this used for menu choices in `09_error_handling/youtube_manager.py`.

---

## ⚠️ Common Mistakes

1. **`=` vs `==`**: `=` assigns a value, `==` compares two values.
2. **Wrong order in an `elif` chain**: a broad check placed first hides the narrower ones below it.
3. **No `else`**: the variable may never be set, which gives a `NameError`.
4. **Gaps in ranges**: `age < 13` then `age > 13` misses 13 itself.
5. **`if x == "a" or "b"`**: this is **always** true, because `"b"` on its own counts as true. Write `if x == "a" or x == "b"`, or `if x in ("a", "b")`.
6. **Comparing strings with different cases**: `"yellow" != "Yellow"`. Use `.lower()` before comparing.

---

## 🎯 Key Takeaways

- Python checks conditions **top to bottom** and runs only the **first** match.
- Use the order of the checks to avoid repeating bounds: `elif age < 20` already knows `age >= 13`.
- Put the **most specific** checks first.
- Always cover the "none of the above" case with `else`.
- Use the ternary for simple two-way choices, and `match` for many exact values.

> ☕ *A good chai wala reads the customer before pouring. Good code checks conditions before acting.*

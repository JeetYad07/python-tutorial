# ☕ Loops: Serving the Whole Queue

> **The idea in one line:** a loop is the chai wala serving customers **one by one** until the queue is empty. You write the steps once, and Python repeats them.

---

## 🧠 The Mental Model: Two Kinds of Loops

| Loop | Use when... | Chai shop version |
|---|---|---|
| `for` | You know **what** to go through: a list, a string, a range | "Serve every customer in this queue" |
| `while` | You repeat **until a condition changes** | "Keep boiling until the milk rises" |

```python
for customer in queue:        # goes through each item
    serve(customer)

while not milk_boiled:        # repeats while the condition is True
    keep_heating()
```

---

## 📂 Practice Problems (see `question.md`)

| File | Problem | Concept practised |
|---|---|---|
| `01_solution.py` | Count positive numbers | Counter pattern |
| `02_solution.py` | Sum of even numbers up to n | Accumulator pattern, `range()` |
| `03_solution.py` | Multiplication table, skipping 5 | `continue` |
| `04_solution.py` | Reverse a string | Building a string step by step |

`question.md` has 6 more problems to try next: first non-repeated character, factorial with `while`, input validation, prime check, finding duplicates, and exponential backoff.

---

## 🔢 Pattern 1: The Counter (`01`)

```python
count = 0
for num in numbers:
    if num > 0:
        count += 1       # +1 each time it matches
```

🍵 Like clicking a tally counter every time a customer orders Masala chai.

---

## ➕ Pattern 2: The Accumulator (`02`)

```python
total = 0
for n in range(1, num + 1):
    if n % 2 == 0:
        total += n       # add the NUMBER itself
```

⚠️ **Counter vs accumulator:**
- `total += 1` → **how many** even numbers there are (counting)
- `total += n` → **the sum** of the even numbers (adding up)

For n = 10, the first gives `5` and the second gives `30`. `02_solution.py` currently uses `+= 1`, so it **counts** the even numbers instead of summing them. Can you spot the fix? 😉

✨ **A shortcut** that goes straight to the evens:
```python
total = sum(range(2, num + 1, 2))
```

---

## 🎯 `range()`, Your Best Friend

| Call | Produces | Note |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | starts at 0 |
| `range(1, 6)` | 1, 2, 3, 4, 5 | the **end is not included** |
| `range(2, 11, 2)` | 2, 4, 6, 8, 10 | step of 2 |
| `range(10, 0, -1)` | 10, 9, ... 1 | counting down |

🧠 To include `n`, write `range(1, n + 1)`.

---

## ⏭️ Pattern 3: `continue` and `break` (`03`)

```python
for i in range(1, 11):
    if i == 5:
        continue          # ⏭️ skip just this round
    print(f"{n} x {i} = {n * i}")
```

| Keyword | What it does | Chai shop version |
|---|---|---|
| `continue` | Skip the **rest of this round** and move on to the next item | "This customer left. Next!" |
| `break` | **Exit the loop** completely | "Milk's finished, shop closed!" |

---

## 🔄 Pattern 4: Building a String (`04`)

```python
reversed_str = ""
for char in "jee":
    reversed_str = char + reversed_str
```

| Step | `char` | `reversed_str` |
|---|---|---|
| 1 | `j` | `"j"` |
| 2 | `e` | `"ej"` |
| 3 | `e` | `"eej"` |

💡 Putting `char` **in front** each time reverses the order. In real code you'd write `"jee"[::-1]`, but building it by hand teaches you how loops work.

---

## 🔁 `while` Loops & Input Validation

```python
while True:
    value = int(input("Enter 1-10: "))
    if 1 <= value <= 10:
        break             # ✅ valid input, exit the loop
    print("Try again!")
```

`while True` + `break` is the standard way to **keep asking until the answer is right**.

⚠️ Make sure something inside a `while` loop eventually makes the condition false, or `break`s out. Otherwise it runs forever. Press `Ctrl+C` to escape.

---

## 🧰 Handy Loop Helpers

```python
for i, tea in enumerate(teas, start=1):   # index + value
    print(i, tea)                         # 1 Masala, 2 Ginger...

for tea, price in zip(teas, prices):      # walk through two lists together
    print(tea, price)

for key, value in menu.items():           # dictionary pairs
    print(key, value)
```

⚠️ Avoid `for i in range(len(teas))` just to get the index. Use `enumerate`.

---

## ⚠️ Common Mistakes

1. **Off-by-one with `range`**: `range(1, n)` stops at `n - 1`.
2. **Counting when you meant to add up**: `+= 1` vs `+= n`.
3. **Infinite `while` loops**: the condition never becomes false.
4. **Changing a list while looping over it**: items get skipped. Loop over a copy (`for x in items[:]`) instead.
5. **Resetting the total inside the loop**: `total = 0` must go **before** the loop, not inside it.

---

## 🎯 Key Takeaways

- `for` → go through a known collection. `while` → repeat until something changes.
- The **counter** (`+= 1`) and the **accumulator** (`+= value`) are the two patterns you'll use most.
- `range(start, stop, step)` never includes `stop`.
- `continue` skips one round; `break` exits the loop.
- Use `enumerate`, `zip` and `.items()` to write cleaner loops.

> ☕ *One recipe, written once, serves the whole queue. That's the magic of loops.*

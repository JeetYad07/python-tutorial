# ☕ Scope & Closures: Whose Chai Is It Anyway?

> **The idea in one line:** scope decides **where a variable can be seen**. A closure is a function that **remembers** variables from where it was created, even after that place is gone.

---

## 📂 What's in This Folder

| File | Concepts |
|---|---|
| `01_scope.py` | Local vs global scope, the `global` keyword, nested functions, closures |

---

## 🧠 The Mental Model: The LEGB Rule

When Python sees a variable name, it searches **four places, in this order**:

```
 L ─ Local      → inside the current function
 E ─ Enclosing  → inside any outer (enclosing) function
 G ─ Global     → at the top level of the file
 B ─ Built-in   → Python's own names (print, len, sum...)
```

It uses the **first** match it finds.

🍵 **Chai shop version:** you're looking for sugar.
1. **L**: check *your own counter* first
2. **E**: then the *kitchen* you're working in
3. **G**: then the *shop's main store*
4. **B**: finally the *wholesale market* that every shop shares

---

## 🏠 Local vs Global

```python
username = "Chaiaurcode"     # 🌍 global

def func():
    username = "chai"        # 🏠 local: a NEW variable, only inside func
    return username

func()          # 'chai'
username        # 'Chaiaurcode'  (the global value is untouched)
```

Assigning a value inside a function creates a **local** variable that **hides** the global one with the same name. It doesn't change the global.

### Reading a global is fine

```python
x = 88
def func1(y):
    return x + y     # x isn't local, so Python finds the global x

func1(2)   # 90
```

---

## ⚠️ The `global` Keyword (Use Rarely!)

```python
x = 88
def func2():
    global x      # "I mean the global x, not a new local one"
    x = 99

func2()
print(x)          # 99
```

🚨 **Why to avoid it:** any function can secretly change a global variable, which makes bugs very hard to track down. It's better to **pass values in and `return` results out**:

```python
def updated(x):
    return 99

x = updated(x)
```

---

## 🎁 Closures: Functions That Remember

```python
def f1():
    x = 99
    def f2():
        print(x)      # x comes from the enclosing f1
    return f2         # return the function itself, without calling it

res = f1()            # f1 has finished...
res()                 # ...but this still prints 99! 🤯
```

`f2` keeps its own copy of the environment it was created in. That's a **closure**.

🍵 **Chai shop version:** the head chef (`f1`) teaches an apprentice (`f2`) a secret spice ratio and then goes home. The apprentice still **remembers** the ratio.

---

## 🏭 Closure in Action: A Function Factory

```python
def chaiCode(num):
    def actual(x):
        return x ** num      # remembers num
    return actual

square = chaiCode(2)        # actual() with num = 2
cube   = chaiCode(3)        # actual() with num = 3

square(3)   # 9
cube(3)     # 27
```

One factory, many specialised functions, each remembering its own `num`.

🍵 It's like a **chai machine factory**: you set it to "2 spoons" or "3 spoons" when it's built, and each machine remembers its own setting forever.

---

## 🔧 Bonus: `nonlocal`

What if the inner function wants to **change** a variable in the enclosing function?

```python
def counter():
    count = 0
    def increment():
        nonlocal count     # "the count from counter(), not a new local one"
        count += 1
        return count
    return increment

next_order = counter()
next_order()   # 1
next_order()   # 2
next_order()   # 3  (it remembers and updates its own count)
```

| Keyword | Refers to |
|---|---|
| `global x` | The `x` at the top level of the file |
| `nonlocal x` | The `x` in the nearest enclosing function |

---

## 🌉 Why Closures Matter

Closures are the engine behind **decorators** (`08_decorators`):

```python
def timer(func):          # outer function receives func
    def wrapper(*args):
        ...               # wrapper remembers func ← closure!
        return func(*args)
    return wrapper
```

Once closures click, decorators become easy.

---

## ⚠️ Common Mistakes

1. **Expecting an assignment inside a function to change the global**: it creates a local instead.
2. **`UnboundLocalError`**: reading a variable and then assigning to it in the same function:
   ```python
   count = 0
   def add():
       count += 1     # ❌ Python thinks count is local, but it hasn't been set yet
   ```
   Fix it with `global count` / `nonlocal count`, or (better) pass the value in and return it.
3. **Overusing `global`**: it hides where data changes.
4. **Calling the inner function when you meant to return it**: `return f2()` returns the *result*; `return f2` returns the *function*.

---

## 🎯 Key Takeaways

- Python looks up names in the order **L → E → G → B**.
- Assigning a value inside a function creates a **local** variable by default.
- `global` / `nonlocal` let you change outer variables. Use them sparingly.
- A **closure** = an inner function + the variables it remembers from its enclosing function.
- Closures power **function factories** and **decorators**.

> ☕ *The chef went home, but the apprentice still remembers the recipe. That's a closure.*

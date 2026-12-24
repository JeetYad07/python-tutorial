# 📺 Error & File Handling: The YouTube Manager

> **The idea in one line:** real programs touch files, users and networks, and **things go wrong**. Good code expects that, handles it, and **always cleans up**.

---

## 📂 What's in This Folder

| File | What it does |
|---|---|
| `error_handle.py` | `try` / `finally` vs the `with` statement for files |
| `youtube_manager.py` | 🎬 A command-line app to list, add, update and delete videos, saved as JSON |
| `youtube.txt` | The data file the app reads and writes (JSON inside) |

---

## 🧠 The Mental Model: `try` / `except` / `else` / `finally`

```python
try:
    risky_thing()              # 🎲 might fail
except FileNotFoundError:
    handle_it()                # 🩹 runs ONLY if that error happens
else:
    celebrate()                # 🎉 runs ONLY if there was NO error
finally:
    clean_up()                 # 🧹 runs ALWAYS, error or not
```

🍵 **Chai shop version:**
- **try**: pour the chai
- **except**: if you spill it, wipe up and pour again
- **else**: no spill? hand it over with a smile
- **finally**: whatever happened, **turn off the stove**

---

## 📄 `error_handle.py`: Always Close Your Files

### The manual way

```python
file = open('youtube.txt', 'w')
try:
    file.write("Chai aur code")
finally:
    file.close()          # 🧹 runs even if write() fails
```

### ✨ The better way: `with`

```python
with open('youtube.txt', 'w') as file:
    file.write("Chai Aur Python")
# file is closed automatically here, even if an error happened
```

`with` is a **context manager**. It's `try` / `finally` built in. Use it for files, database connections, locks... anything that needs cleaning up.

### File modes

| Mode | Meaning | If the file doesn't exist |
|---|---|---|
| `'r'` | Read (the default) | ❌ `FileNotFoundError` |
| `'w'` | Write, **erasing** the old content | ✅ creates it |
| `'a'` | Append to the end | ✅ creates it |
| `'r+'` | Read and write | ❌ error |

⚠️ `'w'` **wipes the file the moment you open it**, before you've written a single byte.

---

## 🎬 `youtube_manager.py`: A Real Mini App

```
 Youtube Manager | Choose an option
1. List all youtube videos
2. Add a new youtube video
3. Update the youtube Video
4. Delete the youtube video
5. Exit the app
```

### The flow

```
 start ─► load_data() ─► [ menu loop ] ─► choice ─► add / update / delete
                              ▲                          │
                              └──── save_data_helper() ◄─┘
```

### 💾 Saving and loading with JSON

```python
def load_data():
    try:
        with open(file_name, 'r') as file:
            return json.load(file)      # JSON text → Python list
    except FileNotFoundError:
        return []                       # 🩹 first run? start empty

def save_data_helper(videos):
    with open(file_name, 'w') as file:
        json.dump(videos, file)         # Python list → JSON text
```

| Function | Direction |
|---|---|
| `json.load(file)` / `json.loads(text)` | JSON → Python |
| `json.dump(obj, file)` / `json.dumps(obj)` | Python → JSON |

🧠 The `s` stands for **string**. With `s` it works on text; without it, on a file.

What's stored in `youtube.txt`:
```json
[{"name": "chai aur python", "time": "50 mins"}, {"name": "Chai aur Javascript", "time": "16 hours"}]
```

### 🔢 Friendly numbering with `enumerate`

```python
for index, video in enumerate(videos, start=1):
    print(f"{index}. {video['name']}, Duration: {video['time']}")
```

Users see `1, 2, 3`, but lists start at `0`. That's why the code uses `videos[index - 1]`.

### ✅ Validating the index

```python
if 1 <= index <= len(videos):
    del videos[index - 1]
else:
    print("Invalid Index selected")
```

### 🔀 `match` / `case` for the menu

```python
match choice:
    case '1': list_all_videos(videos)
    case '2': add_video(videos)
    case '5': break
    case _:   print("Invalid Choice")    # _ = anything else
```

### 🚪 `if __name__ == "__main__":`

```python
if __name__ == "__main__":
    main()
```

This runs `main()` **only when you run this file directly**, not when another file `import`s it.

---

## 🧪 Try to Break It (and Fix It!)

Good error handling comes from asking *"what could go wrong?"*. Try these:

| Try this | What happens | Fix |
|---|---|---|
| Type `abc` when asked for a number | 💥 `ValueError` from `int(input(...))` | Wrap it in `try` / `except ValueError` |
| Empty `youtube.txt` (0 bytes) | 💥 `json.JSONDecodeError` | Catch it in `load_data()` as well |
| Add a video with an empty name | Saved anyway | Check `if not name.strip():` |

```python
def ask_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number 🙏")
```

```python
except (FileNotFoundError, json.JSONDecodeError):
    return []
```

---

## 📚 Common Exceptions Cheat Sheet

| Exception | When |
|---|---|
| `ValueError` | Right type, wrong value: `int("abc")` |
| `TypeError` | Wrong type: `"5" + 5` |
| `KeyError` | Missing dictionary key: `d["nope"]` |
| `IndexError` | List index out of range: `[1, 2][5]` |
| `FileNotFoundError` | Opening a file that doesn't exist with `'r'` |
| `ZeroDivisionError` | `10 / 0` |
| `json.JSONDecodeError` | Invalid JSON |

### Raising your own

```python
if price < 0:
    raise ValueError("Price can't be negative")
```

---

## ⚠️ Common Mistakes

1. **A bare `except:`**: it catches *everything*, even `Ctrl+C`, and hides real bugs. Name the exception you expect.
2. **`except Exception: pass`**: the error disappears silently and you never find out why.
3. **Opening without `with`**: if an error happens, the file stays open.
4. **Opening with `'w'` to read**: your data is erased instantly.
5. **Trusting user input**: `int(input())` will crash on the first typo.

---

## 🎯 Key Takeaways

- `try` → `except` (on error) → `else` (on success) → `finally` (always).
- Use `with open(...)` so files close themselves.
- `json.dump` / `json.load` save and load Python data as text.
- Catch **specific** exceptions and give the user a helpful message.
- Validate every input from a user: numbers, ranges and empty strings.

> 📺 *Every app crashes eventually. Good apps fail politely and clean up after themselves.*

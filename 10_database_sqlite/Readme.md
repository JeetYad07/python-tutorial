# 🗄️ SQLite: The YouTube Manager Gets a Real Database

> **The idea in one line:** in `09_error_handling` we saved videos in a JSON text file. Now we upgrade to a **real database**: SQLite, built right into Python, with no server to install.

---

## 📂 What's in This Folder

| File | What it is |
|---|---|
| `youtube_manager_database.py` | 🎬 The same YouTube Manager, now backed by SQLite |
| `youtube_manager.db` | The database file (created automatically on the first run) |

---

## 🧠 Why Move from a JSON File to a Database?

| JSON file (`09`) | SQLite (`10`) |
|---|---|
| Reads and rewrites the **whole file** on every change | Updates **just one row** |
| You find items by list index (`videos[2]`) | You find items by a **unique ID** (`WHERE id = 2`) |
| Two programs writing at once can corrupt it | Handles safe, all-or-nothing changes |
| Searching = writing a Python loop | Searching = one SQL query |
| Fine for 10 items | Fine for millions |

🍵 **Chai shop version:** JSON is a **notebook**. To change one entry, you rewrite the whole page. A database is a **filing cabinet**: you pull out one card, update it and put it back.

---

## 🔌 The 5-Step Lifecycle

```python
import sqlite3

conn = sqlite3.connect("youtube_manager.db")   # 1️⃣ open (or create) the database file
cur = conn.cursor()                            # 2️⃣ get a cursor, your "pen"
cur.execute("SELECT * FROM videos")            # 3️⃣ run SQL
conn.commit()                                  # 4️⃣ save the changes (for INSERT/UPDATE/DELETE)
conn.close()                                   # 5️⃣ close the connection
```

| Object | Role | Filing cabinet version |
|---|---|---|
| `connection` | The link to the database file | The cabinet itself |
| `cursor` | Runs queries and holds the results | Your hand going through the cards |
| `commit()` | Makes the changes permanent | Locking the drawer |

⚠️ **Forget `commit()` and your changes are lost** when the program ends.

---

## 🏗️ Creating the Table

```sql
CREATE TABLE IF NOT EXISTS videos (
    id   INTEGER PRIMARY KEY,     -- unique number, filled in automatically
    name TEXT NOT NULL,           -- required
    time TEXT NOT NULL            -- required
)
```

- `IF NOT EXISTS`: safe to run every time the app starts.
- `INTEGER PRIMARY KEY`: SQLite gives each new row the next ID **automatically**.
- `NOT NULL`: the database refuses rows with this value missing.

---

## ✍️ CRUD: The Four Things Every App Does

| Operation | SQL | In the app |
|---|---|---|
| **C**reate | `INSERT INTO videos (name, time) VALUES (?, ?)` | `add_videos()` |
| **R**ead | `SELECT * FROM videos` | `list_all_videos()` |
| **U**pdate | `UPDATE videos SET name = ?, time = ? WHERE id = ?` | `update_videos()` |
| **D**elete | `DELETE FROM videos WHERE id = ?` | `delete_videos()` |

```python
def add_videos(new_name, new_time):
    cur.execute("INSERT INTO videos (name, time) VALUES (?, ?)", (new_name, new_time))
    conn.commit()
```

🚨 **Forget the `WHERE` in an `UPDATE` or `DELETE` and it affects every row.** `DELETE FROM videos` with no `WHERE` empties the whole table.

---

## 🛡️ The `?` Placeholder: Your Shield Against SQL Injection

```python
# ❌ NEVER do this
cur.execute(f"DELETE FROM videos WHERE id = {user_input}")

# ✅ ALWAYS do this
cur.execute("DELETE FROM videos WHERE id = ?", (video_id,))
```

**Why?** If a user types `1 OR 1=1`, the f-string version becomes:
```sql
DELETE FROM videos WHERE id = 1 OR 1=1     -- deletes EVERYTHING 💀
```

With `?`, SQLite treats the input purely as a **value**, never as SQL code.

⚠️ The values must be a **tuple**. A single value needs a trailing comma: `(video_id,)`, not `(video_id)`.

---

## 📊 Did It Actually Work? `cur.rowcount`

```python
cur.execute("UPDATE videos SET ... WHERE id = ?", (...))
print("Video updated." if cur.rowcount else f"No video with id {video_id}.")
```

`rowcount` = how many rows the last statement changed. `0` means no video had that ID.

⚠️ It always describes the **most recent** `execute()`. In `delete_videos()`, `list_all_videos()` (which runs a `SELECT`) is called **before** the `rowcount` check. After a `SELECT`, SQLite sets `rowcount` to `-1`, and `-1` counts as true, so the app prints "Video deleted." **even when nothing was deleted**. Save `cur.rowcount` in a variable right after the `DELETE`, or check it before listing.

---

## 🧹 Clean Shutdown with `try` / `finally`

```python
def main():
    try:
        while True:
            ...                 # menu loop
    finally:
        conn.close()            # 🧹 always runs, even after Ctrl+C or a crash
```

The same idea as `09_error_handling`: open → use → **always** close.

---

## 🧪 Input Helpers

```python
def ask_id(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Please Enter a Valid number.")
        return None
```

🧪 **Things to improve next:**
- `ask_id` returns `None` for bad input, but the code still goes on to update or delete with `None`. Check for it, or loop until the input is valid.
- `ask_text` warns about empty input but still **returns** the empty value. Loop until you get real text.

---

## 🔭 Peek Inside the Database

```bash
sqlite3 youtube_manager.db
sqlite> .tables
sqlite> SELECT * FROM videos;
sqlite> .quit
```

Or use a GUI like **DB Browser for SQLite**, or the **SQLite Viewer** extension for VS Code.

---

## ⚠️ Common Mistakes

1. **Forgetting `conn.commit()`**: the changes disappear.
2. **f-strings in SQL**: opens the door to SQL injection. Always use `?`.
3. **`(value)` instead of `(value,)`**: that's not a tuple.
4. **`UPDATE` / `DELETE` without `WHERE`**: changes every row.
5. **Reading `rowcount` after another query has run**: it describes the latest statement only.

---

## 🎯 Key Takeaways

- SQLite = a full SQL database in **one file**, built into Python.
- Lifecycle: `connect` → `cursor` → `execute` → `commit` → `close`.
- **CRUD** = INSERT, SELECT, UPDATE, DELETE.
- **Always** use `?` placeholders to prevent SQL injection.
- Close connections in `finally` (or use `with`).

**Next up:** `12_DB`, a "real" database server (PostgreSQL) running in Docker.

> 🗄️ *A notebook works for ten orders. For ten thousand, you need a filing cabinet.*

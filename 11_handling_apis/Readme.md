# 🌐 Handling APIs: Ordering Data from the Internet

> **The idea in one line:** an API is a **menu for data**. You send a request to a URL, and the server sends back an answer, usually as JSON.

---

## 📂 What's in This Folder

| File | What it does |
|---|---|
| `freeapi_users.py` | Fetches random users from the FreeAPI service and prints a name and country |

**Setup:**
```bash
pip install requests
python freeapi_users.py
```

---

## 🧠 The Mental Model: Request → Response

```
 Your code  ──── GET /randomusers ────►  Server
            ◄─── 200 OK + JSON ───────
```

🍵 **Chai shop version:** you (the client) walk up to the counter (the API) and order from the menu (the endpoint). The kitchen (the server) hands you a tray (the response) with a receipt (the status code) and the chai (the JSON data).

| Part | Example |
|---|---|
| **URL / endpoint** | `.../api/v1/public/randomusers` |
| **Method** | `GET` (read), `POST` (create), `PUT`/`PATCH` (update), `DELETE` |
| **Status code** | `200` OK, `404` Not Found, `500` Server Error |
| **Body** | The data, usually JSON |

---

## 📡 Step by Step: `freeapi_users.py`

```python
import requests

response = requests.get(url)     # 1️⃣ send the request
data = response.json()           # 2️⃣ JSON text → Python dict
```

### Understanding the shape of the response

The API sends back nested JSON like this:
```json
{
  "success": true,
  "data": {
    "data": [
      { "name": { "first": "Aarav" }, "location": { "country": "India" } },
      ...
    ]
  }
}
```

So you go down one level at a time:
```python
data["data"]["data"]            # the list of users
user["name"]["first"]           # 'Aarav'
user["location"]["country"]     # 'India'
```

🧠 **Tip:** `print(data)` first (or open the URL in a browser) to **see the shape** before writing the code that digs into it.

### Checking before trusting

```python
if data["success"] and "data" in data:
    ...
else:
    raise Exception("Failed to fetch user")
```

---

## 🔍 A Subtle Bug: `return` Inside a Loop

```python
for user in user_data["data"]:
    user_name = user["name"]["first"]
    country = user["location"]["country"]
    return user_name, country      # ⚠️ exits on the FIRST user
```

`return` ends the function immediately, so only **one** user is ever returned. That's fine if you want one. To get them all:

```python
users = []
for user in user_data["data"]:
    users.append((user["name"]["first"], user["location"]["country"]))
return users
```

Or as a comprehension (see `13_Comprehension`):
```python
return [(u["name"]["first"], u["location"]["country"]) for u in user_data["data"]]
```

---

## 🛡️ Making It Robust

Network calls fail **all the time**: no internet, a slow server, a typo in the URL. Here's a more solid version:

```python
def fetch_users():
    try:
        response = requests.get(url, timeout=10)   # ⏱️ never wait forever
        response.raise_for_status()                # 💥 raise an error for 4xx/5xx
        return response.json()
    except requests.exceptions.Timeout:
        print("Server is too slow ⏳")
    except requests.exceptions.ConnectionError:
        print("No internet connection 📵")
    except requests.exceptions.HTTPError as e:
        print(f"Server said no: {e}")
```

| Problem | Protection |
|---|---|
| The server never answers | `timeout=10` |
| 404 / 500 errors | `response.raise_for_status()` |
| No internet | `except ConnectionError` |
| The JSON has an unexpected shape | `.get()` instead of `[]`: `user.get("name", {}).get("first")` |

⚠️ In `main()`, only `TypeError` is caught. The `Exception("Failed to fetch user")` raised by the fetch function, and any network error, **won't** be caught. Catch the errors you actually expect to happen.

---

## 📚 HTTP Status Codes Cheat Sheet

| Range | Meaning | Common codes |
|---|---|---|
| **2xx** ✅ | Success | `200` OK, `201` Created, `204` No Content |
| **3xx** ↪️ | Redirect | `301` Moved, `304` Not Modified |
| **4xx** 🙋 | **Your** mistake | `400` Bad Request, `401` Unauthorized, `403` Forbidden, `404` Not Found, `429` Too Many Requests |
| **5xx** 🔥 | **Server's** mistake | `500` Internal Error, `502` Bad Gateway, `503` Unavailable |

---

## 🧰 More `requests` Recipes

```python
# Query parameters: ?page=1&limit=5
requests.get(url, params={"page": 1, "limit": 5})

# Sending JSON (POST)
requests.post(url, json={"name": "Masala Chai", "price": 40})

# Headers (e.g. authentication)
requests.get(url, headers={"Authorization": "Bearer <token>"})
```

🔐 Never hard-code real API keys in your code. Keep them in environment variables or a `.env` file that git ignores.

---

## 🌉 Where This Leads

- **Many API calls at once** → threads (`15_threads_concurrency/07_thread_download.py`) or `aiohttp` (`16_aysnc_python/03_async_three.py`)
- **Saving what you fetch** → SQLite (`10_database_sqlite`) or PostgreSQL (`12_DB`)

---

## ⚠️ Common Mistakes

1. **No `timeout`**: your program can hang forever.
2. **Not checking the status code**: you parse an error page as if it were data.
3. **`return` inside a loop**: you get only the first item.
4. **Assuming the JSON shape**: one missing key gives a `KeyError`. Use `.get()` for optional fields.
5. **Catching the wrong exception**: the real error still crashes the program.

---

## 🎯 Key Takeaways

- An API = a URL that returns data. `requests.get()` fetches it and `.json()` turns it into a Python dict.
- **Look at the JSON's shape first**, then go down level by level.
- Always use a `timeout`, check the status, and handle network errors.
- A `return` inside a loop exits after the first item.

> 🌐 *Order from the menu, check your receipt, then enjoy the chai.*

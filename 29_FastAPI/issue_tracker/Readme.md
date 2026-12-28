# 🐞 Issue Tracker API: The Chai Shop Complaint Book

> **The idea in one line:** a small REST API built with **FastAPI** that lets you create, read, update and delete issues, like a mini Jira that stores everything in a JSON file.

🍵 **Chai shop version:** a customer says "my chai is cold". You write it in the complaint book (**create**), look it up (**read**), mark it as being handled (**update**), and tear the page out when it's no longer needed (**delete**). This project is that book, as an API.

---

## 🚀 Run It

From the `issue_tracker` folder:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python -m uvicorn main:app --reload
```

Now open **http://127.0.0.1:8000/docs**. FastAPI builds this page for you, and you can try every endpoint from the browser.

> ⚠️ Don't run `issue.py` directly. You'll get `No module named 'app'`. Always start the server from this folder.

---

## 📡 The Endpoints

| Method | URL | What it does | Success |
|---|---|---|---|
| `GET` | `/api/v1/issues/` | List all issues | `200` |
| `GET` | `/api/v1/issues/{issue_id}` | Get one issue | `200` |
| `POST` | `/api/v1/issues` | Create an issue | `201` |
| `PUT` | `/api/v1/issues/{issue_id}` | Update an issue | `200` |
| `DELETE` | `/api/v1/issues/{issue_id}` | Delete an issue | `204` (empty response) |

> 👀 **Watch the slash:** listing uses `/issues/` with a slash at the end, creating uses `/issues` without one.

---

## 🎬 The Life of an Issue

**1️⃣ Create it**

```bash
curl -X POST http://127.0.0.1:8000/api/v1/issues \
  -H "Content-Type: application/json" \
  -d '{"title": "Login bug", "description": "Login button does not work", "priority": "medium"}'
```

You get the issue back with an `id`, and its status starts as `open`:

```json
{
  "id": "17cc03ec-4d58-45c3-afa0-1521bdd977c2",
  "title": "Login bug",
  "description": "Login button does not work",
  "priority": "medium",
  "status": "open"
}
```

**2️⃣ Start working on it** (send only the fields you want to change)

```bash
curl -X PUT http://127.0.0.1:8000/api/v1/issues/PASTE_ID_HERE \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

**3️⃣ Delete it**

```bash
curl -X DELETE http://127.0.0.1:8000/api/v1/issues/PASTE_ID_HERE
```

---

## 🧠 What Happens to a Request

```
 Client
   │  POST /api/v1/issues
   ▼
 timer.py      ⏱️  starts the clock
   ▼
 schemas.py    🛂  is the data valid? ── no ──► 422
   ▼ yes
 issue.py      👨‍🍳  does the work
   ▼
 storage.py    📒  reads / writes data/issue.json
   ▼
 Response + X-Process-Time header
```

---

## 📂 Who Does What

```
issue_tracker/
├── main.py                 # creates the app, plugs in the router and middleware
├── app/
│   ├── routes/issue.py     # the 5 endpoints
│   ├── schemas.py          # Pydantic models: what valid data looks like
│   ├── storage.py          # load_data() and save_data()
│   └── middleware/timer.py # times every request
├── data/issue.json         # your saved issues (created on the first POST)
├── basic_server.py         # a first FastAPI warm-up, separate from this app
└── requirements.txt
```

---

## 🛂 The Rules for Data

| Field | Allowed | Create | Update |
|---|---|---|---|
| `title` | 3 to 100 characters (update only checks the 100 limit) | Required | Optional |
| `description` | 5 to 1000 characters | Required | Optional |
| `priority` | `low`, `medium`, `High` | Optional, default `medium` | Optional |
| `status` | `open`, `in_progress`, `closed` | Always starts as `open` | Optional |

> ⚠️ `High` has a capital **H**. Sending `high` gives a `422`.

---

## 🐛 When Something Goes Wrong

| You see | It means | Try this |
|---|---|---|
| `404 Not Found` | No issue has that ID | List all issues and copy the ID again |
| `405 Method Not Allowed` | Wrong method for that URL | Check the slash at the end |
| `422 Unprocessable Content` | Your data broke a rule | Read `loc` (which field) and `msg` (why) in the response |

---

## 💡 Concepts Practised Here

- **`APIRouter`**: keeps the issue routes in their own file, under one prefix
- **Separate models** for create, update and output, because each needs different fields
- **`Enum`**: allows only a fixed set of values
- **`response_model`**: controls what the client gets back
- **`HTTPException`**: you `raise` it, never `return` it
- **Middleware**: code that runs around every request

---

## 🎯 Try It Yourself

1. Make `high` lowercase, to match `low` and `medium`
2. Filter the list: `GET /api/v1/issues/?status=open`
3. Add a `created_at` time to each issue
4. Replace the JSON file with SQLite (see [`10_database_sqlite`](../../10_database_sqlite/Readme.md)). A JSON file is fine for learning, but two requests saving at the same time can overwrite each other

---

> ☕ *Every big app starts as a small CRUD. Brew this one well.*

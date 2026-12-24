# 🐘 PostgreSQL in Docker: A Real Database Server

> **The idea in one line:** SQLite (`10_database_sqlite`) is a database in a single file. PostgreSQL is a **full database server**, and Docker lets you run one on your laptop with **one command** and no messy installation.

---

## 📂 What's in This Folder

| File | What it is |
|---|---|
| `docker-compose.yml` | Starts a PostgreSQL 18 server in a container |
| `docker-notes.md` | 📘 Detailed Docker notes: daily commands, Dockerfile best practices, troubleshooting, plus **interview prep** |

---

## 🧠 SQLite vs PostgreSQL

| | SQLite (`10`) | PostgreSQL (`12`) |
|---|---|---|
| Runs as | A file inside your app | A separate **server** program |
| Setup | None, built into Python | Install it, or 🐳 Docker |
| Many users at once | Limited | ✅ Built for it |
| Best for | Learning, mobile apps, small tools | Web apps, APIs, production |

🍵 **Chai shop version:** SQLite is the **notebook in your own pocket**. PostgreSQL is the **central warehouse** that every branch of your chai chain orders from at the same time.

---

## 🐳 Why Docker?

Installing Postgres directly on your Mac means dealing with versions, background services and leftover files. With Docker:

- ✅ **One command** to start it, one to remove it
- ✅ The **exact same version** on every machine ("works on my machine" is solved)
- ✅ Nothing left behind on your system when you're done

| Term | Meaning | Chai shop version |
|---|---|---|
| **Image** | A read-only template (`postgres:18`) | A packet of chai premix |
| **Container** | A running instance of an image | A cup actually made from the premix |
| **Volume** | Storage that survives the container being removed | The storeroom shelf |

---

## 📄 The Compose File, Line by Line

```yaml
services:
  db:
    image: postgres:18              # 📦 a pinned version, never "latest"
    container_name: postgres_db
    restart: always                 # 🔁 come back up if it crashes
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres   # ⚠️ for local development only
      POSTGRES_DB: mydb             # database created on the first start
    ports:
      - "5432:5432"                 # 🔌 your Mac's port : the container's port
    volumes:
      - pgdata:/var/lib/postgresql  # 💾 data survives restarts

volumes:
  pgdata:
```

🧠 **`ports: "5432:5432"`** means *"connect to `localhost:5432` on my Mac, and Docker forwards it into the container"*. If 5432 is already in use, change it to `"5433:5432"`.

🧠 **Why the volume matters:** containers are throwaway. Without a volume, `docker compose down` would **delete all your data**.

---

## 🚀 Quick Start

```bash
cd 12_DB
docker compose up -d                 # ▶️ start in the background
docker compose ps                    # 👀 is it running?
docker compose logs -f db            # 📜 watch the logs (Ctrl+C to stop watching)

# open a SQL shell inside the container
docker compose exec db psql -U postgres -d mydb
```

Inside `psql`:
```sql
CREATE TABLE videos (id SERIAL PRIMARY KEY, name TEXT NOT NULL, time TEXT NOT NULL);
INSERT INTO videos (name, time) VALUES ('Chai aur Python', '50 mins');
SELECT * FROM videos;
\dt        -- list tables
\q         -- quit
```

### Stopping

| Command | Containers | Data |
|---|---|---|
| `docker compose stop` | Paused | ✅ Kept |
| `docker compose down` | Removed | ✅ Kept (in the volume) |
| `docker compose down -v` | Removed | ❌ **DELETED** |

---

## 🐍 Connecting from Python

```bash
pip install "psycopg[binary]"
```

```python
import psycopg

with psycopg.connect(
    host="localhost", port=5432,
    user="postgres", password="postgres", dbname="mydb",
) as conn:
    with conn.cursor() as cur:
        cur.execute("INSERT INTO videos (name, time) VALUES (%s, %s)",
                    ("Chai aur Docker", "30 mins"))
        cur.execute("SELECT * FROM videos")
        print(cur.fetchall())
    # with psycopg, leaving the block commits automatically ✅
```

| | SQLite (`10`) | PostgreSQL |
|---|---|---|
| Placeholder | `?` | `%s` |
| Auto ID | `INTEGER PRIMARY KEY` | `SERIAL` or `GENERATED ALWAYS AS IDENTITY` |
| Connect | `sqlite3.connect("file.db")` | `psycopg.connect(host=..., ...)` |

🧪 **Challenge:** port `10_database_sqlite/youtube_manager_database.py` to Postgres. Only the connection line, the placeholders and the `CREATE TABLE` need to change.

---

## 🔐 Golden Rules

- 🔒 `postgres` / `postgres` is fine **only on your laptop**. For anything real, keep passwords in a `.env` file that git ignores.
- 📌 **Pin versions** (`postgres:18`), never `latest`.
- 💾 Always use a **volume** for database data.
- 🧹 `down -v` deletes data. Double-check before running it.

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `port is already allocated` | Something is using 5432: `lsof -i :5432`, or map `"5433:5432"` |
| Changed `POSTGRES_PASSWORD` and nothing happened | These settings only apply on the **first** start. Remove the volume to start fresh (⚠️ this deletes the data) |
| Python can't connect | Is it running? Check with `docker compose ps`. Inside another container, the host is `db`, not `localhost` |
| The data disappeared | You probably ran `down -v` |

📘 More in **`docker-notes.md`**: Dockerfiles, multi-stage builds, health checks, security, and a full interview prep section.

---

## 🎯 Key Takeaways

- PostgreSQL is a production-grade database **server**. SQLite is a single-file database.
- Docker runs Postgres with **one command**, the same way on every machine.
- **Image** = template, **container** = running instance, **volume** = data that lasts.
- Connect from Python with `psycopg` and `%s` placeholders.
- `down` keeps the data; `down -v` **deletes** it.

> 🐘 *From a pocket notebook to a central warehouse. Your chai chain is ready to scale.*

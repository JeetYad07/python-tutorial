# Docker Notes

Two parts: **(A) what I actually use in this project**, and **(B) interview prep for 4.5+ years of experience**.

---

# Part A — Using Docker in My Projects

## 1. Core concepts (one line each)

| Term | Meaning |
|---|---|
| **Image** | Read-only template (OS + runtime + app). Built from a `Dockerfile`. |
| **Container** | A running instance of an image. Disposable. |
| **Volume** | Storage managed by Docker that survives container removal. |
| **Bind mount** | Maps a host folder into a container (good for live code reload). |
| **Network** | Lets containers talk to each other by service name. |
| **Registry** | Where images live (Docker Hub, GHCR, ECR). |
| **Compose** | YAML file to define and run multi-container apps. |

## 2. Commands I use daily

```bash
# Images
docker images                       # list images
docker pull postgres:18             # download image
docker rmi <image>                  # remove image
docker build -t myapp:1.0 .         # build from Dockerfile in current dir

# Containers
docker ps                           # running containers
docker ps -a                        # all containers (incl. stopped)
docker run -d --name web -p 8000:8000 myapp:1.0
docker stop <name> / docker start <name>
docker rm <name>                    # remove stopped container
docker logs -f <name>               # follow logs
docker exec -it <name> bash         # shell inside container (use sh on alpine)
docker inspect <name>               # full JSON config (IP, mounts, env)
docker stats                        # live CPU / memory usage

# Cleanup
docker system df                    # disk usage
docker system prune                 # remove unused containers/networks/images
docker volume prune                 # remove unused volumes  (DELETES DATA!)
```

## 3. Docker Compose commands

```bash
docker compose up -d                # start all services in background
docker compose up -d --build        # rebuild images, then start
docker compose ps                   # status of services
docker compose logs -f db           # follow logs of one service
docker compose exec db psql -U postgres -d mydb   # run command in service
docker compose stop                 # stop (keep containers)
docker compose down                 # stop + remove containers & network (data kept)
docker compose down -v              # also remove volumes (data GONE)
docker compose config               # validate + print final merged config
```

## 4. My Postgres setup (`docker-compose.yml`)

```yaml
services:
  db:
    image: postgres:18
    restart: always
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: mydb
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql   # Postgres 18+ path; <=17 used /var/lib/postgresql/data

volumes:
  pgdata:
```

Connect from Python: `host=localhost port=5432 user=postgres password=postgres dbname=mydb`.

From **another container in the same compose file**, host is the **service name** → `host=db`, not `localhost`.

## 5. A good Python Dockerfile

```dockerfile
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copy requirements first -> this layer is cached until requirements change
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Don't run as root
RUN useradd -m appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

`.dockerignore` (keeps image small and secrets out):
```
.venv/
__pycache__/
*.pyc
.git/
.env
```

## 6. App + DB together

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    env_file: .env
    environment:
      DATABASE_URL: postgresql://postgres:postgres@db:5432/mydb
    depends_on:
      db:
        condition: service_healthy      # wait until DB is actually ready

  db:
    image: postgres:18
    env_file: .env
    volumes:
      - pgdata:/var/lib/postgresql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 3s
      retries: 5

volumes:
  pgdata:
```

## 7. Project rules I follow

- **Pin image versions** (`postgres:18`, `python:3.13-slim`) — never rely on `latest`.
- **Secrets in `.env`**, and `.env` in `.gitignore`. Commit a `.env.example` instead.
- **Named volumes for DB data**, never a folder inside the git repo.
- **Use `slim`/`alpine` base images** to keep images small.
- **Order Dockerfile steps** from least to most frequently changing (deps before code).
- **Run as non-root user.**
- **One process per container** (API in one, DB in another, worker in another).
- **Healthchecks + `depends_on: condition: service_healthy`** instead of sleeps.
- **Log to stdout/stderr** — Docker collects it; don't write log files inside containers.

## 8. Common problems & fixes

| Problem | Likely cause / fix |
|---|---|
| `port is already allocated` | Something else uses the port. `lsof -i :5432`, or map `"5433:5432"`. |
| App can't reach DB with `localhost` | Inside a container, use service name (`db`). |
| DB data disappeared | Ran `down -v`, or no volume configured. |
| Postgres won't start, missing password | `POSTGRES_PASSWORD` not set. |
| Changed `POSTGRES_PASSWORD` but no effect | Env vars only apply on **first init**. Remove volume to re-init (loses data). |
| Code change not reflected | Rebuild: `docker compose up -d --build`, or use a bind mount in dev. |
| Container exits immediately | `docker logs <name>` — usually CMD fails or no foreground process. |
| Image is huge | Use slim base, multi-stage build, `.dockerignore`, `--no-cache-dir`. |

---

# Part B — Interview Prep (4.5+ Years)

At this level interviewers expect **why** and **trade-offs**, not just commands. Have a real story ready: *"In my project, I containerised X, hit problem Y, solved it with Z."*

## 1. Fundamentals

**Q: Docker vs Virtual Machine?**
VMs virtualise hardware and each runs a full guest OS (heavy, minutes to boot). Containers share the host kernel and isolate processes using **namespaces** (isolation: PID, network, mount, user…) and **cgroups** (resource limits: CPU, memory). So containers are lightweight and start in seconds, but isolation is weaker than a VM.

**Q: Image vs container?**
Image = immutable template of layers. Container = image + a thin writable layer + running process.

**Q: What are image layers? Why do they matter?**
Each `RUN`, `COPY`, `ADD` creates a layer. Layers are cached and shared between images. If a layer changes, **all layers after it are rebuilt** — so put rarely changing steps (installing dependencies) before frequently changing ones (copying source code).

**Q: `CMD` vs `ENTRYPOINT`?**
`ENTRYPOINT` = the fixed executable. `CMD` = default arguments (easily overridden by `docker run image <args>`). Common pattern: `ENTRYPOINT ["python"]` + `CMD ["app.py"]`.

**Q: Exec form vs shell form?**
`CMD ["python", "app.py"]` (exec) runs the process as PID 1 and it receives signals (SIGTERM) → graceful shutdown. `CMD python app.py` (shell) wraps it in `/bin/sh -c`, which may not forward signals → container gets killed after timeout.

**Q: `COPY` vs `ADD`?**
`COPY` just copies. `ADD` can also extract tar files and fetch URLs. Prefer `COPY` — it's explicit.

**Q: `RUN` vs `CMD`?**
`RUN` executes at **build** time (creates a layer). `CMD` executes at **container start**.

**Q: `EXPOSE` vs `-p`?**
`EXPOSE` is documentation only. `-p host:container` actually publishes the port.

**Q: `ARG` vs `ENV`?**
`ARG` exists only during build. `ENV` persists into the running container.

## 2. Storage

**Q: Volume vs bind mount vs tmpfs?**
- **Volume** — managed by Docker, portable, best for DB data in production.
- **Bind mount** — host path mapped in; great for local dev hot reload; depends on host folder structure.
- **tmpfs** — in memory only; for temporary/sensitive data.

**Q: What happens to data when a container is removed?**
The writable layer is deleted. Only data in volumes/bind mounts survives.

## 3. Networking

**Q: Network drivers?**
- **bridge** (default) — private network on one host; containers talk via IP or name (on user-defined bridges).
- **host** — container shares host network stack; no port mapping, no isolation.
- **none** — no networking.
- **overlay** — spans multiple hosts (Swarm).

**Q: How do containers in Compose find each other?**
Compose creates a user-defined network; Docker's embedded DNS resolves **service names** to container IPs. So the API connects to `db:5432`.

## 4. Optimisation & security (expected at senior level)

**Q: How do you reduce image size?**
Slim/alpine base, **multi-stage builds**, `.dockerignore`, combine `RUN` commands and clean caches in the same layer, `pip install --no-cache-dir`, don't install dev tools in production images.

**Q: What is a multi-stage build?**
Build in one stage (with compilers/build tools), copy only the final artefacts to a small runtime stage.
```dockerfile
FROM python:3.13 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

FROM python:3.13-slim
WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/* && rm -rf /wheels
COPY . .
CMD ["python", "main.py"]
```

**Q: Docker security best practices?**
- Run as non-root (`USER`).
- Use minimal, pinned, trusted base images; scan images (Trivy, Docker Scout).
- Never bake secrets into images (`ENV PASSWORD=...` is visible in `docker history`). Use env at runtime, Docker/K8s secrets, or a vault.
- Read-only filesystem where possible, drop Linux capabilities, avoid `--privileged`.
- Set resource limits (memory/CPU) so one container can't starve the host.

**Q: Why is Alpine sometimes a bad choice for Python?**
Alpine uses **musl** instead of glibc, so many prebuilt Python wheels don't work → packages compile from source (slow builds, sometimes bigger images). `python:*-slim` (Debian) is usually the safer choice.

## 5. Operations & debugging

**Q: Container keeps restarting. How do you debug?**
`docker ps -a` (exit code) → `docker logs <c>` → `docker inspect <c>` (env, mounts, health) → run the image with a shell (`docker run -it --entrypoint sh image`) and start the command manually.

**Q: Common exit codes?**
`0` normal, `1` app error, `137` killed by SIGKILL (often **OOM** — out of memory), `143` SIGTERM (graceful stop).

**Q: Restart policies?**
`no`, `on-failure`, `always`, `unless-stopped`.

**Q: `depends_on` — does it wait for the DB to be ready?**
By default it only waits for the container to **start**, not be ready. Use a `healthcheck` + `condition: service_healthy`, and still add retry logic in the app.

**Q: How do you handle graceful shutdown?**
Docker sends SIGTERM, waits (default 10s), then SIGKILL. Use exec-form CMD, handle SIGTERM in the app (close DB connections, finish requests).

## 6. Docker in the bigger picture

**Q: Docker Compose vs Kubernetes?**
Compose: single host, local dev / small deployments. Kubernetes: cluster orchestration — scheduling, self-healing, auto-scaling, rolling updates, service discovery, secrets/config management.

**Q: How does Docker fit into CI/CD?**
CI builds the image → runs tests inside it → scans it → tags it (git SHA, semantic version) → pushes to registry → CD deploys that exact image to staging/prod. Same image across all environments = "works on my machine" solved.

**Q: How do you tag images?**
Avoid deploying `latest`. Use immutable tags like git commit SHA plus semantic versions (`myapp:1.4.2`, `myapp:3f9c2ab`).

**Q: How do you handle config across environments (dev/staging/prod)?**
Same image, different config via environment variables / `.env` files / compose override files (`docker-compose.override.yml`, `-f docker-compose.prod.yml`) / K8s ConfigMaps & Secrets. Follows the **12-factor app** principle.

## 7. Scenario questions to prepare answers for

1. "Your Docker image is 2 GB. How would you shrink it?"
2. "The app works locally but fails in the container. How do you debug?"
3. "How would you run DB migrations in a containerised setup?" (separate one-off container/job before app starts, or entrypoint script — discuss trade-offs)
4. "How do you persist and back up Postgres data running in Docker?" (volumes + `pg_dump` on schedule; managed DB in prod)
5. "Container is getting OOM killed." (exit 137, check `docker stats`, set limits, profile memory)
6. "How do you keep secrets out of images and git?"
7. "Builds are slow in CI." (layer ordering, BuildKit cache, cache mounts, registry cache)

## 8. Quick revision checklist

- [ ] Explain namespaces + cgroups
- [ ] Image layers & build cache ordering
- [ ] CMD vs ENTRYPOINT, exec vs shell form
- [ ] Volume vs bind mount
- [ ] Bridge network + DNS by service name
- [ ] Multi-stage builds
- [ ] Non-root user, no secrets in images, image scanning
- [ ] Healthchecks & `depends_on` conditions
- [ ] Exit code 137 = OOM
- [ ] Compose vs Kubernetes
- [ ] Docker in a CI/CD pipeline
- [ ] One real project story with a problem you solved

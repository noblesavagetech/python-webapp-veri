# python-webapp-veri

[![CI](https://github.com/NobleSavageGlobal/python-webapp-veri/actions/workflows/ci.yml/badge.svg)](https://github.com/NobleSavageGlobal/python-webapp-veri/actions/workflows/ci.yml)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/NobleSavageGlobal/python-webapp-veri)

> **Noble Savage Global** — Python web application service template.  
> Production-ready, modular Flask app with CI/CD, Codespace support, and a clear service-layer architecture.

---

## 📁 Project Structure

```
python-webapp-veri/
├── main.py                   # Entry point (dev server + Gunicorn target)
├── requirements.txt          # Production dependencies
├── requirements-dev.txt      # Development / test dependencies
├── pyproject.toml            # Tool configuration (pytest, black, isort, flake8)
├── .env.example              # Environment variable template
├── .gitignore
├── .devcontainer/
│   └── devcontainer.json     # One-click Codespace configuration
├── .github/
│   └── workflows/
│       └── ci.yml            # Lint + test CI pipeline
├── src/
│   ├── app.py                # Flask application factory
│   ├── api/
│   │   ├── health.py         # /health and /ready endpoints
│   │   └── routes.py         # /api/v1/* endpoints
│   ├── config/
│   │   └── settings.py       # Environment-based configuration
│   ├── services/
│   │   └── example_service.py  # Business logic layer
│   └── utils/
│       └── logger.py         # Shared logger factory
├── tests/
│   ├── conftest.py           # Shared pytest fixtures
│   ├── unit/
│   │   └── test_services.py
│   └── integration/
│       └── test_api.py
└── docs/                     # Architecture docs and API references
```

---

## 🚀 Quick Start

### 1 — Clone and set up environment

```bash
git clone https://github.com/NobleSavageGlobal/python-webapp-veri.git
cd python-webapp-veri
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env          # edit .env with your secrets
```

### 2 — Run the development server

```bash
python main.py
# → http://localhost:5000
```

### 3 — Run in production with Gunicorn

```bash
pip install -r requirements.txt
gunicorn main:app --bind 0.0.0.0:5000 --workers 4
```

---

## 💻 GitHub Codespaces (one-click)

Click the badge above or navigate to:  
`https://codespaces.new/NobleSavageGlobal/python-webapp-veri`

The Codespace will automatically:
- Install all dependencies
- Copy `.env.example` → `.env`
- Forward port **5000** and open a preview
- Configure VS Code with the Python, Black, and isort extensions

---

## 🧪 Testing

```bash
pytest                        # run all tests with coverage
pytest tests/unit/            # unit tests only
pytest tests/integration/     # integration tests only
```

---

## 🔍 Linting & Formatting

```bash
black src tests               # auto-format
isort src tests               # sort imports
flake8 src tests              # style check
```

---

## 🌐 API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Liveness probe |
| GET | `/ready` | Readiness probe |
| GET | `/api/v1/status` | API version and status |
| GET | `/api/v1/info` | Service information |
| POST | `/api/v1/echo` | Echo JSON body (integration testing) |
| GET | `/api/v1/repositories` | List all Noble Savage Global repositories |
| GET | `/api/v1/repositories?category=<cat>` | Filter repositories by category (`platform`, `intelligence`, `infrastructure`, `legal-finance`) |
| GET | `/api/v1/repositories/<name>` | Get a single repository by its short name |

---

## ⚙️ Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_ENV` | `development` | `development` / `production` / `testing` |
| `FLASK_DEBUG` | `1` | Enable Flask debug mode (`0` in production) |
| `SECRET_KEY` | *(required in prod)* | Flask secret key |
| `HOST` | `0.0.0.0` | Bind address |
| `PORT` | `5000` | Bind port |
| `ALLOWED_ORIGINS` | `http://localhost:5000` | CORS-allowed origins (comma-separated) |
| `LOG_LEVEL` | `INFO` | Logging level (`DEBUG` / `INFO` / `WARNING` / `ERROR`) |

See `.env.example` for the full template.

---

## 🏗️ Architecture

```
Request
  │
  ▼
Flask (src/app.py — application factory)
  │
  ├── Blueprint: health  (/health, /ready)
  └── Blueprint: api_v1  (/api/v1/*)
         │
         ▼
     Service Layer (src/services/)
         │
         ▼
     (Future: Database / External APIs)
```

**Design principles:**
- **Factory pattern** — `create_app()` allows easy testing and environment switching
- **Blueprint separation** — health checks and domain APIs are isolated
- **Service layer** — business logic never lives in route handlers
- **Config-as-code** — all configuration comes from environment variables via `src/config/settings.py`

---

## 🔄 CI/CD Pipeline

GitHub Actions runs on every push and pull request:

1. **Lint** — `black`, `isort`, `flake8`
2. **Test** — `pytest` on Python 3.11 and 3.12 with coverage reporting

To add a deployment stage (Vercel / Railway / AWS), extend `.github/workflows/ci.yml`.

---

## 📋 Project Management Recommendations

| Priority | Action |
|----------|--------|
| 🔴 High | Set `SECRET_KEY` and disable debug in production |
| 🔴 High | Add a real database (PostgreSQL via `flask-sqlalchemy`) |
| 🟡 Medium | Add authentication (JWT via `flask-jwt-extended`) |
| 🟡 Medium | Wire Sentry or Datadog for error and performance monitoring |
| 🟢 Low | Add OpenAPI/Swagger docs (`flask-openapi3` or `flasgger`) |
| 🟢 Low | Containerize with Docker and add `docker-compose.yml` |

---

## 📜 License

MIT — see [LICENSE](LICENSE) for details.

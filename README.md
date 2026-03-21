# python-webapp-veri

A production-ready Python/Flask web application — the Codespace-based home for your
[GitHub Spark](https://githubnext.com/projects/github-spark) applications when you need
to develop without the Spark runtime.

---

## ✨ Open in a Codespace (no Spark usage needed)

Click the button below to launch a fully configured GitHub Codespace.
All dependencies are installed automatically — the Flask server starts on port 5000.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/NobleSavageGlobal/python-webapp-veri)

---

## Why this repository?

GitHub Spark lets you create AI-powered web applications (nanoapps) directly in your
browser.  When you hit the Spark usage limit — or simply want more control — you can
copy your app code into this repository and continue developing it inside a
**GitHub Codespace** with no Spark quota consumed.

---

## Quick start (local or Codespace)

```bash
# 1. Clone and enter the repo (skip inside a Codespace — already done)
git clone https://github.com/NobleSavageGlobal/python-webapp-veri.git
cd python-webapp-veri

# 2. Create a virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

# 3. Copy the example environment file
cp .env.example .env               # edit .env as needed

# 4. Run the development server
python main.py
# → http://localhost:5000
```

---

## Migrating a Spark app into this repo

1. **Export your Spark app** — copy the app's source files into a new sub-directory
   inside this repository (e.g. `apps/my-spark-app/`).
2. **Register the app** — add an entry to `_REGISTRY` in
   `src/services/spark_app_registry.py` with `status="migrated"`.
3. **Install any extra dependencies** — add them to `requirements.txt` and run
   `pip install -r requirements-dev.txt`.
4. **Open a Codespace** — click the *Open in GitHub Codespaces* badge above or go to
   **Code → Codespaces → New codespace** on GitHub.
5. **Run your app** — the Codespace forwards port 5000 automatically; use
   `python main.py` or run the app's own entry point.

---

## Project structure

```
.
├── .devcontainer/
│   └── devcontainer.json      # Codespace configuration (Python 3.11, VS Code extensions)
├── .github/
│   └── workflows/ci.yml       # CI — lint + test on push / PR
├── src/
│   ├── api/                   # Flask blueprints (health + domain routes)
│   ├── config/                # Environment-based configuration
│   ├── services/
│   │   └── spark_app_registry.py  # Registry of migrated Spark apps
│   └── utils/                 # Logging helpers
├── tests/
│   ├── integration/           # HTTP endpoint tests
│   └── unit/                  # Service-layer tests
├── main.py                    # Application entry point
├── requirements.txt           # Runtime dependencies
└── requirements-dev.txt       # Dev/test dependencies
```

---

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Liveness probe |
| GET | `/ready` | Readiness probe |
| GET | `/api/v1/status` | API version and status |
| GET | `/api/v1/info` | Service information |
| POST | `/api/v1/echo` | Echo JSON body (testing helper) |
| GET | `/api/v1/apps` | List all migrated Spark apps (`?status=` filter) |
| GET | `/api/v1/apps/<name>` | Get a single app by name |

---

## Running tests

```bash
pytest                                      # run all tests
pytest --cov=src --cov-report=term-missing  # with coverage report
```

---

## Linting

```bash
black src tests        # auto-format
isort src tests        # sort imports
flake8 src tests       # style check
```

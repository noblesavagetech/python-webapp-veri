"""Application entry point.

Usage
-----
    python main.py                 # development server
    gunicorn main:app              # production via Gunicorn
"""

from src.app import create_app
from src.config import get_config

app = create_app()

if __name__ == "__main__":
    cfg = get_config()
    app.run(host=cfg.HOST, port=cfg.PORT, debug=cfg.DEBUG)

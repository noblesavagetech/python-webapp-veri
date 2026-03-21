"""Flask application factory."""

from flask import Flask
from flask_cors import CORS

from src.api import api_bp, health_bp
from src.config import get_config
from src.utils import get_logger

logger = get_logger(__name__)


def create_app() -> Flask:
    """Create and configure the Flask application."""
    config = get_config()

    app = Flask(__name__)
    app.config.from_object(config)

    CORS(app, origins=config.ALLOWED_ORIGINS)

    app.register_blueprint(health_bp)
    app.register_blueprint(api_bp)

    logger.info("Application created (env=%s)", app.config.get("ENV", "unknown"))
    return app

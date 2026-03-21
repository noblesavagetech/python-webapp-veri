"""Shared pytest fixtures."""

import pytest

from src.app import create_app


@pytest.fixture()
def app():
    """Create a Flask test application."""
    import os

    os.environ["FLASK_ENV"] = "testing"
    application = create_app()
    application.config["TESTING"] = True
    return application


@pytest.fixture()
def client(app):
    """Return a Flask test client."""
    return app.test_client()

"""Health-check endpoints."""

from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health():
    """Liveness probe — confirms the process is running."""
    return jsonify({"status": "ok"}), 200


@health_bp.get("/ready")
def ready():
    """Readiness probe — confirms the app can serve traffic."""
    return jsonify({"status": "ready"}), 200

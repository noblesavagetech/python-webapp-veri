"""Health-check and core API routes."""

from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health_check():
    """Return service liveness status."""
    return jsonify({"status": "ok", "service": "python-webapp-veri"}), 200


@health_bp.get("/ready")
def readiness_check():
    """Return service readiness status."""
    return jsonify({"status": "ready"}), 200

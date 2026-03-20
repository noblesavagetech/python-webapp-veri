"""Example domain API routes."""

from flask import Blueprint, jsonify, request

api_bp = Blueprint("api", __name__, url_prefix="/api/v1")


@api_bp.get("/status")
def status():
    """Return API version and status."""
    return jsonify({"version": "1.0.0", "status": "operational"}), 200


@api_bp.get("/info")
def info():
    """Return basic service information."""
    return (
        jsonify(
            {
                "name": "python-webapp-veri",
                "description": "Noble Savage Python web application",
                "docs": "/docs",
            }
        ),
        200,
    )


@api_bp.post("/echo")
def echo():
    """Echo back the JSON body — useful for integration testing."""
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"error": "Request body must be valid JSON"}), 400
    return jsonify({"echo": data}), 200

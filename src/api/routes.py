"""Domain API routes."""

from flask import Blueprint, jsonify, request

from src.services import SparkAppRegistry

api_bp = Blueprint("api", __name__, url_prefix="/api/v1")

_registry = SparkAppRegistry()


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
                "description": "Noble Savage Python web application — Codespace-ready project hub.",  # noqa: E501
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


@api_bp.get("/apps")
def list_apps():
    """Return the catalog of Spark applications hosted in this repository.

    Query Parameters
    ----------------
    status : str, optional
        Filter results to a specific status (``active``, ``migrated``, ``archived``).
    """
    status_filter = request.args.get("status", "").strip()
    if status_filter:
        apps = _registry.list_by_status(status_filter)
    else:
        apps = _registry.list_all()

    return (
        jsonify(
            {
                "apps": [a.to_dict() for a in apps],
                "total": len(apps),
                "statuses": _registry.list_statuses(),
            }
        ),
        200,
    )


@api_bp.get("/apps/<string:name>")
def get_app(name: str):
    """Return a single Spark app entry by its short name."""
    app_entry = _registry.get_by_name(name)
    if app_entry is None:
        return jsonify({"error": f"App '{name}' not found"}), 404
    return jsonify(app_entry.to_dict()), 200

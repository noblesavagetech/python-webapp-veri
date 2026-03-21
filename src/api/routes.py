"""Example domain API routes."""

from flask import Blueprint, jsonify, request

from src.services import RepositoryRegistry

api_bp = Blueprint("api", __name__, url_prefix="/api/v1")

_registry = RepositoryRegistry()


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


@api_bp.get("/repositories")
def list_repositories():
    """Return the Noble Savage Global repository catalog.

    Query Parameters
    ----------------
    category : str, optional
        Filter results to a specific category (``platform``, ``intelligence``,
        ``infrastructure``, ``legal-finance``).
    """
    category = request.args.get("category", "").strip()
    if category:
        repos = _registry.list_by_category(category)
    else:
        repos = _registry.list_all()

    return (
        jsonify(
            {
                "repositories": [r.to_dict() for r in repos],
                "total": len(repos),
                "categories": _registry.list_categories(),
            }
        ),
        200,
    )


@api_bp.get("/repositories/<string:name>")
def get_repository(name: str):
    """Return a single repository by its short name."""
    repo = _registry.get_by_name(name)
    if repo is None:
        return jsonify({"error": f"Repository '{name}' not found"}), 404
    return jsonify(repo.to_dict()), 200

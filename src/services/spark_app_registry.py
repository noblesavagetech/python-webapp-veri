"""Spark App Registry — catalog of GitHub Spark applications migrated to Codespaces.

GitHub Spark is a tool for creating AI-powered web applications (nanoapps).
When Spark usage limits are reached, apps can be exported as standalone code
and developed in GitHub Codespaces instead.

This registry is the single source of truth for every app that has been
migrated from Spark into this repository so they can be run and developed
inside a Codespace without requiring the Spark runtime.

App statuses
------------
migrated
    App code has been copied into this repo and runs independently in a Codespace.
active
    App is actively being developed in this Codespace environment.
archived
    App is no longer maintained but preserved for reference.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

VALID_STATUSES = frozenset(["active", "migrated", "archived"])


@dataclass(frozen=True)
class SparkApp:
    """Represents a single Spark application entry in the registry."""

    name: str
    description: str
    status: str
    entry_point: str
    tech_stack: list[str] = field(default_factory=list)
    spark_url: Optional[str] = None

    def to_dict(self) -> dict:
        """Return a JSON-serialisable dictionary."""
        return {
            "name": self.name,
            "description": self.description,
            "status": self.status,
            "entry_point": self.entry_point,
            "tech_stack": list(self.tech_stack),
            "spark_url": self.spark_url,
        }


# ---------------------------------------------------------------------------
# Static registry — add your migrated Spark apps here
# ---------------------------------------------------------------------------

_REGISTRY: list[SparkApp] = [
    SparkApp(
        name="python-webapp-veri",
        description=(
            "Noble Savage Python web application — service template and Codespace project hub."
        ),
        status="active",
        entry_point="main.py",
        tech_stack=["Python", "Flask", "GitHub Actions", "Codespaces"],
        spark_url=None,
    ),
]


# ---------------------------------------------------------------------------
# Registry class
# ---------------------------------------------------------------------------


class SparkAppRegistry:
    """In-memory registry of Spark applications available in this Codespace."""

    def __init__(self, apps: Optional[list[SparkApp]] = None) -> None:
        self._apps: list[SparkApp] = apps if apps is not None else list(_REGISTRY)

    # ------------------------------------------------------------------
    # Query helpers
    # ------------------------------------------------------------------

    def list_all(self) -> list[SparkApp]:
        """Return all registered apps."""
        return list(self._apps)

    def list_by_status(self, status: str) -> list[SparkApp]:
        """Return apps filtered by *status* (case-insensitive)."""
        normalized = status.lower()
        return [a for a in self._apps if a.status == normalized]

    def get_by_name(self, name: str) -> Optional[SparkApp]:
        """Return the app with the given *name*, or ``None`` if not found."""
        for app in self._apps:
            if app.name == name:
                return app
        return None

    def list_statuses(self) -> list[str]:
        """Return the sorted list of distinct statuses present in the registry."""
        return sorted({a.status for a in self._apps})

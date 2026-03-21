"""Repository registry — catalog of all NobleSavageGlobal repositories.

This module provides a static, structured inventory of every repository in the
Noble Savage Global GitHub organisation.  It is the single source of truth for
project discovery and classification, and is surfaced via the
``/api/v1/repositories`` API endpoints.

Categories
----------
platform
    Customer-facing applications and service platforms.
intelligence
    AI agents, research tools, and intelligence-suite projects.
infrastructure
    Shared libraries, DevOps utilities, and scaffolding repositories.
legal-finance
    Legal, tax, and financial tooling.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

VALID_CATEGORIES = frozenset(["platform", "intelligence", "infrastructure", "legal-finance"])

VALID_STATUSES = frozenset(["production", "development", "experimental", "archived"])


@dataclass(frozen=True)
class Repository:
    """Represents a single repository entry in the Noble Savage ecosystem."""

    name: str
    full_name: str
    html_url: str
    description: str
    category: str
    status: str
    tech_stack: list[str] = field(default_factory=list)
    language: Optional[str] = None

    def to_dict(self) -> dict:
        """Return a JSON-serialisable dictionary."""
        return {
            "name": self.name,
            "full_name": self.full_name,
            "html_url": self.html_url,
            "description": self.description,
            "category": self.category,
            "status": self.status,
            "tech_stack": list(self.tech_stack),
            "language": self.language,
        }


# ---------------------------------------------------------------------------
# Static registry
# ---------------------------------------------------------------------------

_REGISTRY: list[Repository] = [
    Repository(
        name="python-webapp-veri",
        full_name="NobleSavageGlobal/python-webapp-veri",
        html_url="https://github.com/NobleSavageGlobal/python-webapp-veri",
        description="Noble Savage Python web application — service template and project hub.",
        category="infrastructure",
        status="development",
        tech_stack=["Python", "Flask", "GitHub Actions"],
        language="Python",
    ),
    Repository(
        name="bba-client-platform",
        full_name="NobleSavageGlobal/bba-client-platform",
        html_url="https://github.com/NobleSavageGlobal/bba-client-platform",
        description=(
            "BBA Services client intake platform, financials capabilities, "
            "automation workflows, and admin dashboard infrastructure."
        ),
        category="platform",
        status="development",
        tech_stack=["TypeScript", "React", "Node.js"],
        language="TypeScript",
    ),
    Repository(
        name="bba-intelligence-suite",
        full_name="NobleSavageGlobal/bba-intelligence-suite",
        html_url="https://github.com/NobleSavageGlobal/bba-intelligence-suite",
        description="Noble Savage AI ecosystem / financial intelligence / command center.",
        category="intelligence",
        status="development",
        tech_stack=["Python", "AI/ML", "APIs"],
        language="Python",
    ),
    Repository(
        name="BBA-Powered-By-Noble-Savage",
        full_name="NobleSavageGlobal/BBA-Powered-By-Noble-Savage",
        html_url="https://github.com/NobleSavageGlobal/BBA-Powered-By-Noble-Savage",
        description="BBA Powered By Noble Savage — core service application.",
        category="platform",
        status="development",
        tech_stack=["Python"],
        language="Python",
    ),
    Repository(
        name="lexcore",
        full_name="NobleSavageGlobal/lexcore",
        html_url="https://github.com/NobleSavageGlobal/lexcore",
        description=(
            "Legal · Tax · Real Estate · Heritage · Political · "
            "Self-Aware and Business intelligence platform."
        ),
        category="legal-finance",
        status="development",
        tech_stack=["Python", "AI/ML"],
        language="Python",
    ),
    Repository(
        name="VOLTRON-Powered-by-Noble-Savage",
        full_name="NobleSavageGlobal/VOLTRON-Powered-by-Noble-Savage",
        html_url="https://github.com/NobleSavageGlobal/VOLTRON-Powered-by-Noble-Savage",
        description="VOLTRON — Defender of the Universe. Unified AI orchestration platform.",
        category="intelligence",
        status="experimental",
        tech_stack=["Python", "AI/ML", "Orchestration"],
        language="Python",
    ),
    Repository(
        name="Thoth",
        full_name="NobleSavageGlobal/Thoth",
        html_url="https://github.com/NobleSavageGlobal/Thoth",
        description="Thoth — Problem Solving & Research intelligence agent.",
        category="intelligence",
        status="experimental",
        tech_stack=["Python", "AI/ML"],
        language="Python",
    ),
    Repository(
        name="Manus_app",
        full_name="NobleSavageGlobal/Manus_app",
        html_url="https://github.com/NobleSavageGlobal/Manus_app",
        description="Manus application — TypeScript-based Noble Savage service.",
        category="platform",
        status="development",
        tech_stack=["TypeScript", "React"],
        language="TypeScript",
    ),
]

# Fast lookup by name
_INDEX: dict[str, Repository] = {r.name: r for r in _REGISTRY}


# ---------------------------------------------------------------------------
# Service API
# ---------------------------------------------------------------------------


class RepositoryRegistry:
    """Query interface over the static repository catalog."""

    def list_all(self) -> list[Repository]:
        """Return every repository in the registry."""
        return list(_REGISTRY)

    def list_by_category(self, category: str) -> list[Repository]:
        """Return repositories whose *category* matches (case-insensitive)."""
        cat = category.strip().lower()
        return [r for r in _REGISTRY if r.category.lower() == cat]

    def get_by_name(self, name: str) -> Optional[Repository]:
        """Return a single repository by its short *name*, or ``None``."""
        return _INDEX.get(name)

    def list_categories(self) -> list[str]:
        """Return the sorted list of all category names in use."""
        return sorted({r.category for r in _REGISTRY})

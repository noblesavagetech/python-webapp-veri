"""Example service layer — business logic lives here, not in routes."""

from __future__ import annotations


class ExampleService:
    """Placeholder service demonstrating the service-layer pattern."""

    def greet(self, name: str) -> str:
        """Return a greeting for *name*."""
        if not name or not name.strip():
            raise ValueError("name must not be empty")
        return f"Hello, {name.strip()}!"

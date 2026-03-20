"""Unit tests for the service layer."""

import pytest

from src.services import ExampleService


class TestExampleService:
    def setup_method(self):
        self.service = ExampleService()

    def test_greet_returns_greeting(self):
        assert self.service.greet("Alice") == "Hello, Alice!"

    def test_greet_strips_whitespace(self):
        assert self.service.greet("  Bob  ") == "Hello, Bob!"

    def test_greet_empty_name_raises(self):
        with pytest.raises(ValueError, match="name must not be empty"):
            self.service.greet("")

    def test_greet_blank_name_raises(self):
        with pytest.raises(ValueError, match="name must not be empty"):
            self.service.greet("   ")

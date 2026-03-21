"""Unit tests for SparkAppRegistry."""

import pytest

from src.services.spark_app_registry import VALID_STATUSES, SparkApp, SparkAppRegistry

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture()
def sample_apps():
    return [
        SparkApp(
            name="app-one",
            description="First test app",
            status="active",
            entry_point="app_one/main.py",
            tech_stack=["Python", "Flask"],
            spark_url="https://spark.github.com/app-one",
        ),
        SparkApp(
            name="app-two",
            description="Second test app",
            status="migrated",
            entry_point="app_two/main.py",
            tech_stack=["Python"],
        ),
        SparkApp(
            name="app-three",
            description="Third test app",
            status="archived",
            entry_point="app_three/main.py",
            tech_stack=["JavaScript", "React"],
        ),
    ]


@pytest.fixture()
def registry(sample_apps):
    return SparkAppRegistry(apps=sample_apps)


# ---------------------------------------------------------------------------
# SparkApp.to_dict
# ---------------------------------------------------------------------------


class TestSparkAppToDict:
    def test_contains_all_fields(self, sample_apps):
        d = sample_apps[0].to_dict()
        assert set(d.keys()) == {
            "name",
            "description",
            "status",
            "entry_point",
            "tech_stack",
            "spark_url",
        }

    def test_tech_stack_is_list(self, sample_apps):
        d = sample_apps[0].to_dict()
        assert isinstance(d["tech_stack"], list)

    def test_spark_url_none_when_not_set(self, sample_apps):
        d = sample_apps[1].to_dict()
        assert d["spark_url"] is None


# ---------------------------------------------------------------------------
# SparkAppRegistry.list_all
# ---------------------------------------------------------------------------


class TestListAll:
    def test_returns_all_apps(self, registry, sample_apps):
        assert len(registry.list_all()) == len(sample_apps)

    def test_returns_copy(self, registry):
        result = registry.list_all()
        result.clear()
        assert len(registry.list_all()) > 0


# ---------------------------------------------------------------------------
# SparkAppRegistry.list_by_status
# ---------------------------------------------------------------------------


class TestListByStatus:
    def test_active_apps(self, registry):
        result = registry.list_by_status("active")
        assert len(result) == 1
        assert result[0].name == "app-one"

    def test_migrated_apps(self, registry):
        result = registry.list_by_status("migrated")
        assert len(result) == 1
        assert result[0].name == "app-two"

    def test_archived_apps(self, registry):
        result = registry.list_by_status("archived")
        assert len(result) == 1
        assert result[0].name == "app-three"

    def test_unknown_status_returns_empty(self, registry):
        assert registry.list_by_status("nonexistent") == []


# ---------------------------------------------------------------------------
# SparkAppRegistry.get_by_name
# ---------------------------------------------------------------------------


class TestGetByName:
    def test_returns_matching_app(self, registry):
        app = registry.get_by_name("app-one")
        assert app is not None
        assert app.name == "app-one"

    def test_returns_none_for_unknown_name(self, registry):
        assert registry.get_by_name("does-not-exist") is None


# ---------------------------------------------------------------------------
# SparkAppRegistry.list_statuses
# ---------------------------------------------------------------------------


class TestListStatuses:
    def test_returns_sorted_distinct_statuses(self, registry):
        statuses = registry.list_statuses()
        assert statuses == sorted(set(statuses))
        assert set(statuses) == {"active", "archived", "migrated"}


# ---------------------------------------------------------------------------
# VALID_STATUSES constant
# ---------------------------------------------------------------------------


class TestValidStatuses:
    def test_all_expected_statuses_present(self):
        assert {"active", "migrated", "archived"} <= VALID_STATUSES

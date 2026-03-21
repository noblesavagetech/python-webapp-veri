"""Integration tests for the HTTP API."""

import json


class TestHealthEndpoints:
    def test_health_returns_ok(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        data = response.get_json()
        assert data["status"] == "ok"

    def test_ready_returns_ready(self, client):
        response = client.get("/ready")
        assert response.status_code == 200
        data = response.get_json()
        assert data["status"] == "ready"


class TestApiV1Endpoints:
    def test_status_endpoint(self, client):
        response = client.get("/api/v1/status")
        assert response.status_code == 200
        data = response.get_json()
        assert data["status"] == "operational"
        assert "version" in data

    def test_info_endpoint(self, client):
        response = client.get("/api/v1/info")
        assert response.status_code == 200
        data = response.get_json()
        assert data["name"] == "python-webapp-veri"

    def test_echo_endpoint_with_valid_json(self, client):
        payload = {"message": "hello"}
        response = client.post(
            "/api/v1/echo",
            data=json.dumps(payload),
            content_type="application/json",
        )
        assert response.status_code == 200
        data = response.get_json()
        assert data["echo"] == payload

    def test_echo_endpoint_with_no_body_returns_400(self, client):
        response = client.post("/api/v1/echo", content_type="application/json")
        assert response.status_code == 400


class TestAppsEndpoints:
    def test_list_apps_returns_200(self, client):
        response = client.get("/api/v1/apps")
        assert response.status_code == 200
        data = response.get_json()
        assert "apps" in data
        assert "total" in data
        assert "statuses" in data

    def test_list_apps_total_matches_apps_count(self, client):
        response = client.get("/api/v1/apps")
        data = response.get_json()
        assert data["total"] == len(data["apps"])

    def test_list_apps_filter_by_status(self, client):
        response = client.get("/api/v1/apps?status=active")
        assert response.status_code == 200
        data = response.get_json()
        assert all(a["status"] == "active" for a in data["apps"])

    def test_get_app_by_name_returns_200(self, client):
        response = client.get("/api/v1/apps/python-webapp-veri")
        assert response.status_code == 200
        data = response.get_json()
        assert data["name"] == "python-webapp-veri"

    def test_get_app_by_unknown_name_returns_404(self, client):
        response = client.get("/api/v1/apps/does-not-exist")
        assert response.status_code == 404
        data = response.get_json()
        assert "error" in data

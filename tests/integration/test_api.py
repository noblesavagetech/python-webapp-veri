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

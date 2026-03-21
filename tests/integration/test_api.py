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


class TestRepositoriesEndpoints:
    def test_list_repositories_returns_200(self, client):
        response = client.get("/api/v1/repositories")
        assert response.status_code == 200

    def test_list_repositories_response_has_required_keys(self, client):
        data = client.get("/api/v1/repositories").get_json()
        assert "repositories" in data
        assert "total" in data
        assert "categories" in data

    def test_list_repositories_returns_all_repos(self, client):
        data = client.get("/api/v1/repositories").get_json()
        assert data["total"] >= 8
        assert len(data["repositories"]) == data["total"]

    def test_list_repositories_filter_by_category(self, client):
        data = client.get("/api/v1/repositories?category=platform").get_json()
        assert data["total"] > 0
        assert all(r["category"] == "platform" for r in data["repositories"])

    def test_list_repositories_unknown_category_returns_empty(self, client):
        data = client.get("/api/v1/repositories?category=unknown").get_json()
        assert data["total"] == 0
        assert data["repositories"] == []

    def test_list_repositories_each_repo_has_required_fields(self, client):
        data = client.get("/api/v1/repositories").get_json()
        required = {
            "name",
            "full_name",
            "html_url",
            "description",
            "category",
            "status",
            "tech_stack",
        }
        for repo in data["repositories"]:
            assert required.issubset(repo.keys()), f"Missing keys in {repo['name']}"

    def test_get_repository_by_name_returns_200(self, client):
        response = client.get("/api/v1/repositories/python-webapp-veri")
        assert response.status_code == 200
        data = response.get_json()
        assert data["name"] == "python-webapp-veri"

    def test_get_repository_by_name_returns_404_for_unknown(self, client):
        response = client.get("/api/v1/repositories/does-not-exist")
        assert response.status_code == 404
        data = response.get_json()
        assert "error" in data

    def test_categories_list_is_sorted(self, client):
        data = client.get("/api/v1/repositories").get_json()
        cats = data["categories"]
        assert cats == sorted(cats)

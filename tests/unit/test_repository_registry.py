"""Unit tests for RepositoryRegistry service."""

from src.services import RepositoryRegistry


class TestRepositoryRegistry:
    def setup_method(self):
        self.registry = RepositoryRegistry()

    # ------------------------------------------------------------------
    # list_all
    # ------------------------------------------------------------------

    def test_list_all_returns_non_empty_list(self):
        repos = self.registry.list_all()
        assert isinstance(repos, list)
        assert len(repos) > 0

    def test_list_all_contains_this_repo(self):
        names = [r.name for r in self.registry.list_all()]
        assert "python-webapp-veri" in names

    def test_list_all_contains_known_repos(self):
        names = {r.name for r in self.registry.list_all()}
        expected = {
            "python-webapp-veri",
            "bba-client-platform",
            "bba-intelligence-suite",
            "lexcore",
            "VOLTRON-Powered-by-Noble-Savage",
            "Thoth",
            "Manus_app",
            "BBA-Powered-By-Noble-Savage",
        }
        assert expected.issubset(names)

    # ------------------------------------------------------------------
    # list_by_category
    # ------------------------------------------------------------------

    def test_list_by_category_returns_matching_repos(self):
        repos = self.registry.list_by_category("platform")
        assert all(r.category == "platform" for r in repos)
        assert len(repos) > 0

    def test_list_by_category_is_case_insensitive(self):
        lower = self.registry.list_by_category("intelligence")
        upper = self.registry.list_by_category("INTELLIGENCE")
        assert [r.name for r in lower] == [r.name for r in upper]

    def test_list_by_category_unknown_returns_empty(self):
        repos = self.registry.list_by_category("nonexistent-category")
        assert repos == []

    def test_infrastructure_category_contains_this_repo(self):
        repos = self.registry.list_by_category("infrastructure")
        names = [r.name for r in repos]
        assert "python-webapp-veri" in names

    # ------------------------------------------------------------------
    # get_by_name
    # ------------------------------------------------------------------

    def test_get_by_name_returns_repo(self):
        repo = self.registry.get_by_name("lexcore")
        assert repo is not None
        assert repo.name == "lexcore"

    def test_get_by_name_unknown_returns_none(self):
        repo = self.registry.get_by_name("does-not-exist")
        assert repo is None

    def test_repo_has_required_fields(self):
        repo = self.registry.get_by_name("bba-intelligence-suite")
        assert repo.full_name.startswith("NobleSavageGlobal/")
        assert repo.html_url.startswith("https://github.com/")
        assert repo.description
        assert repo.category
        assert repo.status

    # ------------------------------------------------------------------
    # list_categories
    # ------------------------------------------------------------------

    def test_list_categories_is_sorted(self):
        cats = self.registry.list_categories()
        assert cats == sorted(cats)

    def test_list_categories_contains_all_expected(self):
        cats = set(self.registry.list_categories())
        assert {"platform", "intelligence", "infrastructure", "legal-finance"}.issubset(cats)

    # ------------------------------------------------------------------
    # to_dict
    # ------------------------------------------------------------------

    def test_to_dict_has_all_keys(self):
        repo = self.registry.get_by_name("python-webapp-veri")
        d = repo.to_dict()
        for key in (
            "name",
            "full_name",
            "html_url",
            "description",
            "category",
            "status",
            "tech_stack",
            "language",
        ):
            assert key in d, f"Missing key: {key}"

    def test_to_dict_tech_stack_is_list(self):
        repo = self.registry.get_by_name("python-webapp-veri")
        assert isinstance(repo.to_dict()["tech_stack"], list)

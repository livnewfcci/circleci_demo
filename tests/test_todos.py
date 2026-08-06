import pytest
from app import create_app
from app.routes import _reset


@pytest.fixture(autouse=True)
def reset_store():
    """Wipe the in-memory store before every test."""
    _reset()
    yield


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


# ── LIST ──────────────────────────────────────────────────────────────────────

class TestListTodos:
    def test_empty_list(self, client):
        r = client.get("/todos")
        assert r.status_code == 200
        assert r.get_json() == []

    def test_returns_all_todos(self, client):
        client.post("/todos", json={"title": "Buy milk"})
        client.post("/todos", json={"title": "Walk dog"})
        r = client.get("/todos")
        assert r.status_code == 200
        assert len(r.get_json()) == 2


# ── CREATE ────────────────────────────────────────────────────────────────────

class TestCreateTodo:
    def test_creates_with_title(self, client):
        r = client.post("/todos", json={"title": "Buy milk"})
        assert r.status_code == 201
        body = r.get_json()
        assert body["title"] == "Buy milk"
        assert body["done"] is False
        assert "id" in body

    def test_missing_title_returns_400(self, client):
        r = client.post("/todos", json={})
        assert r.status_code == 400

    def test_empty_title_returns_400(self, client):
        r = client.post("/todos", json={"title": "  "})
        assert r.status_code == 400

    def test_ids_are_unique(self, client):
        r1 = client.post("/todos", json={"title": "First"})
        r2 = client.post("/todos", json={"title": "Second"})
        assert r1.get_json()["id"] != r2.get_json()["id"]


# ── GET ONE ───────────────────────────────────────────────────────────────────

class TestGetTodo:
    def test_get_existing(self, client):
        created = client.post("/todos", json={"title": "Buy milk"}).get_json()
        r = client.get(f"/todos/{created['id']}")
        assert r.status_code == 200
        assert r.get_json()["title"] == "Buy milk"

    def test_get_missing_returns_404(self, client):
        r = client.get("/todos/999")
        assert r.status_code == 404


# ── UPDATE ────────────────────────────────────────────────────────────────────

class TestUpdateTodo:
    def test_update_title(self, client):
        todo = client.post("/todos", json={"title": "Old"}).get_json()
        r = client.patch(f"/todos/{todo['id']}", json={"title": "New"})
        assert r.status_code == 200
        assert r.get_json()["title"] == "New"

    def test_mark_done(self, client):
        todo = client.post("/todos", json={"title": "Task"}).get_json()
        r = client.patch(f"/todos/{todo['id']}", json={"done": True})
        assert r.status_code == 200
        assert r.get_json()["done"] is True

    def test_empty_title_returns_400(self, client):
        todo = client.post("/todos", json={"title": "Task"}).get_json()
        r = client.patch(f"/todos/{todo['id']}", json={"title": ""})
        assert r.status_code == 400

    def test_invalid_done_type_returns_400(self, client):
        todo = client.post("/todos", json={"title": "Task"}).get_json()
        r = client.patch(f"/todos/{todo['id']}", json={"done": "yes"})
        assert r.status_code == 400

    def test_update_missing_returns_404(self, client):
        r = client.patch("/todos/999", json={"title": "Ghost"})
        assert r.status_code == 404


# ── DELETE ────────────────────────────────────────────────────────────────────

class TestDeleteTodo:
    def test_delete_existing(self, client):
        todo = client.post("/todos", json={"title": "Temp"}).get_json()
        r = client.delete(f"/todos/{todo['id']}")
        assert r.status_code == 204

    def test_deleted_todo_is_gone(self, client):
        todo = client.post("/todos", json={"title": "Temp"}).get_json()
        client.delete(f"/todos/{todo['id']}")
        r = client.get(f"/todos/{todo['id']}")
        assert r.status_code == 404

    def test_delete_missing_returns_404(self, client):
        r = client.delete("/todos/999")
        assert r.status_code == 404

from flask import Blueprint, jsonify, request, abort

todos_bp = Blueprint("todos", __name__)

# In-memory store: { id: { id, title, done } }
_todos = {}
_next_id = 1


def _reset():
    """Reset store — used by tests."""
    global _todos, _next_id
    _todos = {}
    _next_id = 1


@todos_bp.get("/todos")
def list_todos():
    return jsonify(list(_todos.values())), 200


@todos_bp.post("/todos")
def create_todo():
    global _next_id
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    if not title:
        abort(400, description="'title' is required")
    todo = {"id": _next_id, "title": title, "done": False}
    _todos[_next_id] = todo
    _next_id += 1
    return jsonify(todo), 201


@todos_bp.get("/todos/<int:todo_id>")
def get_todo(todo_id):
    todo = _todos.get(todo_id)
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")
    return jsonify(todo), 200


@todos_bp.patch("/todos/<int:todo_id>")
def update_todo(todo_id):
    todo = _todos.get(todo_id)
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")
    data = request.get_json(silent=True) or {}
    if "title" in data:
        title = data["title"].strip()
        if not title:
            abort(400, description="'title' cannot be empty")
        todo["title"] = title
    if "done" in data:
        if not isinstance(data["done"], bool):
            abort(400, description="'done' must be a boolean")
        todo["done"] = data["done"]
    return jsonify(todo), 200


@todos_bp.delete("/todos/<int:todo_id>")
def delete_todo(todo_id):
    todo = _todos.pop(todo_id, None)
    if todo is None:
        abort(404, description=f"Todo {todo_id} not found")
    return "", 204


@todos_bp.errorhandler(400)
@todos_bp.errorhandler(404)
def handle_error(e):
    return jsonify({"error": e.description}), e.code

# To-Do API — CircleCI Learning Project

A minimal Flask REST API for learning CircleCI pipelines.

## Project Structure

```
todo-app/
├── app/
│   ├── __init__.py      # App factory
│   └── routes.py        # CRUD endpoints
├── tests/
│   └── test_todos.py    # Full test suite
├── .circleci/
│   └── config.yml       # Pipeline config
├── requirements.txt
├── pytest.ini
├── .flake8
└── run.py
```

## Running Locally

```bash
pip install -r requirements.txt
python run.py
```

## Running Tests

```bash
python -m pytest
```

## API Endpoints

| Method   | Path             | Description        |
|----------|------------------|--------------------|
| `GET`    | `/todos`         | List all todos     |
| `POST`   | `/todos`         | Create a todo      |
| `GET`    | `/todos/:id`     | Get one todo       |
| `PATCH`  | `/todos/:id`     | Update a todo      |
| `DELETE` | `/todos/:id`     | Delete a todo      |

### Examples

```bash
# Create
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'

# List
curl http://localhost:5000/todos

# Mark done
curl -X PATCH http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"done": true}'

# Delete
curl -X DELETE http://localhost:5000/todos/1
```

## CircleCI Pipeline

```
lint ──► test ──► deploy (main branch only)
```

- **lint** — flake8 checks `app/` and `tests/`
- **test** — pytest with coverage report, results stored as artifacts
- **deploy** — placeholder; add your Heroku/Render/Railway commands

## Learning Progression

1. Push this repo and watch the pipeline run
2. Break a test intentionally — see the pipeline fail
3. Add a linting error — see lint catch it before tests run
4. Add a manual approval step before deploy
5. Add environment variables for a real deployment target

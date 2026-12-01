# Smart Task Management System

A task manager with a FastAPI REST backend, SQLite storage and a plain JavaScript frontend.

## Features
- Create, view, update and delete tasks
- Priority, status, category and due date for each task
- Input validation with Pydantic

## Tech stack
Python, FastAPI, SQLite, HTML, CSS, JavaScript

## API
| Method | Path | Purpose |
|---|---|---|
| POST | /tasks | Create a task |
| GET | /tasks | List tasks |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Run locally
```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
In a second terminal:
```bash
cd frontend
python -m http.server 5500
```
Open http://localhost:5500. API docs are at http://127.0.0.1:8000/docs.

## Planned
- Authentication
- Automated tests
- Docker
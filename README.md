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

Install Python 3.11 or newer. On Windows, enable **Add python.exe to PATH** during installation and restart your terminal or VS Code.

### Windows (PowerShell)

Run these commands from the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Keep the backend running. Open a second terminal in the project folder and start the frontend:

```powershell
.\.venv\Scripts\python.exe -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

### macOS / Linux

From the project folder:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn backend.main:app --reload
```

In a second terminal, also in the project folder:

```bash
.venv/bin/python -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

Open http://127.0.0.1:5500. API docs are at http://127.0.0.1:8000/docs.

SQLite storage and the tasks table are created automatically on the first database request; no separate database setup is required with the listed dependencies.

Keep both terminals running while using the app. Press **Ctrl+C** in each terminal to stop it. On subsequent runs, only run the backend and frontend server commands.

If your browser opens `http://[::]:5500/` and shows `ERR_ADDRESS_INVALID`, use `http://127.0.0.1:5500` instead. The frontend command above binds explicitly to that address.

## Planned
- Authentication
- Automated tests
- Docker

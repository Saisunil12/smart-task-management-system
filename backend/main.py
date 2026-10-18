import sqlite3
from datetime import date
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

try:
    from mysql.connector import Error as MySqlError
except ImportError:
    MySqlError = None

from backend.Database import get_db_connection

app = FastAPI(title="Smart Task Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)

DB_ERRORS = (sqlite3.Error,)
if MySqlError is not None:
    DB_ERRORS = (sqlite3.Error, MySqlError)


class Task(BaseModel):
    title: str
    description: str | None = None
    priority: Literal["low", "medium", "high"] = "medium"
    status: Literal["pending", "completed"] = "pending"
    due_date: date | None = None
    category: Literal["Work", "Personal", "Study", "Other"] = "Other"


@app.get("/")
def home():
    return {"message": "Smart Task Management API is running"}


@app.get("/test-db")
def test_database():
    connection = None
    try:
        connection = get_db_connection()
        return {"message": "Database connected successfully!"}
    except DB_ERRORS:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )
    finally:
        if connection is not None:
            connection.close()


@app.post("/tasks", status_code=201)
def create_task(task: Task):
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO tasks
            (title, description, priority, status, due_date, category)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                task.title,
                task.description,
                task.priority,
                task.status,
                task.due_date,
                task.category
            )
        )

        connection.commit()
        return {
            "message": "Task created successfully",
            "task_id": cursor.lastrowid
        }

    except DB_ERRORS:
        raise HTTPException(status_code=500, detail="Could not create task")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.get("/tasks")
def get_tasks():
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM tasks ORDER BY id DESC")

        rows = cursor.fetchall()
        tasks = []
        for row in rows:
            if hasattr(row, "keys"):
                tasks.append(dict(row))
            else:
                tasks.append(dict(zip([column[0] for column in cursor.description], row)))

        return {"tasks": tasks}

    except DB_ERRORS:
        raise HTTPException(status_code=500, detail="Could not fetch tasks")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE tasks
            SET title=?, description=?, priority=?,
                status=?, due_date=?, category=?
            WHERE id=?
            """,
            (
                task.title,
                task.description,
                task.priority,
                task.status,
                task.due_date,
                task.category,
                task_id
            )
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")

        connection.commit()
        return {"message": "Task updated successfully"}

    except DB_ERRORS:
        raise HTTPException(status_code=500, detail="Could not update task")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM tasks WHERE id=?",
            (task_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")

        connection.commit()
        return {"message": "Task deleted successfully"}

    except DB_ERRORS:
        raise HTTPException(status_code=500, detail="Could not delete task")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
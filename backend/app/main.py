import os
from contextlib import asynccontextmanager, contextmanager

import psycopg
from fastapi import FastAPI, HTTPException
from psycopg.rows import dict_row
from pydantic import BaseModel, Field

class TaskInput(BaseModel):
    title: str = Field(min_length=1, max_length=180)
    done: bool = False


@contextmanager
def require_task_store():
    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        raise HTTPException(503, "Task store unavailable")
    try:
        with psycopg.connect(database_url, connect_timeout=3, row_factory=dict_row) as connection:
            yield connection
    except psycopg.Error as error:
        raise HTTPException(503, "Task store unavailable") from error


def initialize_task_store(connection):
    # Concurrent workers may initialize their shared database on first use.
    connection.execute("SELECT pg_advisory_xact_lock(%s)", (91357204,))
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            title varchar(180) NOT NULL CHECK (char_length(title) > 0),
            done boolean NOT NULL
        )
        """
    )


@asynccontextmanager
async def lifespan(_app: FastAPI):
    from fastapi.concurrency import run_in_threadpool

    await run_in_threadpool(initialize)
    yield


def initialize():
    try:
        with require_task_store() as connection:
            initialize_task_store(connection)
    except HTTPException:
        # Health and task requests report the unavailable store until it is initialized.
        return


app = FastAPI(title="BrokenButHonest Task Tracker", lifespan=lifespan)


@app.get("/health")
def health():
    with require_task_store() as connection:
        connection.execute("SELECT 1 FROM tasks LIMIT 1")
    return {"status": "ok"}


@app.get("/api/tasks")
def tasks():
    with require_task_store() as connection:
        return connection.execute("SELECT title, done FROM tasks ORDER BY id").fetchall()


@app.post("/api/tasks", status_code=201)
def create(task: TaskInput):
    with require_task_store() as connection:
        return connection.execute(
            "INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING title, done",
            (task.title, task.done),
        ).fetchone()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Task API")


# --- Pydantic models (the "shape" of our data) ---

class TaskCreate(BaseModel):
    """What the client sends when creating a task."""
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


class Task(TaskCreate):
    """What the API returns: everything in TaskCreate, plus an id."""
    id: int


# --- In-memory "database" (resets every time the server restarts) ---

tasks: dict[int, Task] = {}
next_id: int = 1


# --- Endpoints ---

@app.get("/")
async def home() -> dict[str, str]:
    return {"message": "Task API is running"}


@app.get("/tasks")
def list_tasks() -> list[Task]:
    return list(tasks.values())


@app.get("/tasks/{task_id}")
def get_task(task_id: int) -> Task:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
    return tasks[task_id]


@app.post("/tasks", status_code=201)
def create_task(task_in: TaskCreate) -> Task:
    global next_id
    task = Task(id=next_id, **task_in.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task

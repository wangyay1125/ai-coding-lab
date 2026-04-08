from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from db import init_db
import repo

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    done: Optional[bool] = None

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/tasks")
def list_tasks():
    return repo.list_tasks()

@app.post("/tasks")
def create_task(payload: TaskCreate):
    return repo.create_task(payload.title)

@app.put("/tasks/{task_id}")
def update_task(task_id: int, payload: TaskUpdate):
    item, err = repo.update_task(task_id, payload.title, payload.done)
    if err == "NO_FIELDS":
        raise HTTPException(status_code=400, detail="No fields to update")
    if err == "NOT_FOUND":
        raise HTTPException(status_code=404, detail="Task not found")
    return item

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    ok = repo.delete_task(task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}

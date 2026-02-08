from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="To-Do API")

tasks = []

class Task(BaseModel):
    title: str
    completed: bool = False

@app.get("/")
def home():
    return {"message": "To-Do API is running"}

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return task

@app.get("/tasks")
def get_tasks():
    return tasks
@app.post("/tasks")
def create_task(task: Task):
    task_dict = task.dict()
    task_dict["id"] = len(tasks) + 1
    tasks.append(task_dict)
    return task_dict
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}
    return {"error": "Task not found"}
@app.put("/tasks/{task_id}")
def mark_task_complete(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task
    return {"error": "Task not found"}


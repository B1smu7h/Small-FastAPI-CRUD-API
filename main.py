from fastapi import FastAPI
from database import engine, SessionLocal, Base
from models import TaskDB
from schemas import Task

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/tasks")
def get_tasks():
    db = SessionLocal()

    tasks = db.query(TaskDB).all()

    return {
        "tasks": [
            {"id": task.id, "task": task.task}
            for task in tasks
        ]
    }


@app.post("/tasks")
def add_task(task: Task):
    db = SessionLocal()

    new_task = TaskDB(task=task.task)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {"id": new_task.id, "task": new_task.task}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    db = SessionLocal()

    task = db.get(TaskDB, task_id)

    if task is None:
        return {"error": "Task not found"}

    db.delete(task)
    db.commit()

    return {"message": "Task deleted"}


@app.patch("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    db = SessionLocal()

    task = db.get(TaskDB, task_id)

    if task is None:
        return {"error": "Task not found"}

    task.task = updated_task.task

    db.commit()
    db.refresh(task)

    return {"id": task.id, "task": task.task}


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    db = SessionLocal()

    task = db.get(TaskDB, task_id)

    if task is None:
        return {"error": "Task not found"}

    return {"id": task.id, "task": task.task}
from database import engine, get_db
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Base, Task
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)


class TaskCreate(BaseModel):
    name: str


@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):  # noqa: B008
    tasks = db.scalars(select(Task).order_by(Task.id)).all()
    return tasks


@app.post("/tasks")
def add_task(task: TaskCreate, db: Session = Depends(get_db)):  # noqa: B008
    db_task = Task(
        name=task.name,
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@app.patch("/tasks/{task_id}")
def change_status(task_id: int, db: Session = Depends(get_db)):  # noqa: B008
    task = db.get(Task, task_id)
    if task is None:
        return {"message": "Task not found"}
    task.is_done = not task.is_done
    db.commit()
    db.refresh(task)
    return task.is_done


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):  # noqa: B008
    task = db.get(Task, task_id)
    if task is None:
        return {"message": "Task was not found"}
    db.delete(task)
    db.commit()
    return task

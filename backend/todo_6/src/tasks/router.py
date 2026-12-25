from fastapi import APIRouter, Depends, HTTPException,status
from src.utils.db import get_db
from src.tasks.schemas import TaskSchema, TaskResponseSchema, UpdateTaskSchema
from src.tasks import controller
from sqlalchemy.orm import Session 


task_router = APIRouter(tags = ["Tasks"])

@task_router.get("/single/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def task_by_id(task_id: int, db: Session = Depends(get_db)):
    return controller.task_by_id(task_id, db)


@task_router.get("/all_tasks", response_model=list[TaskResponseSchema], status_code=status.HTTP_200_OK)
def all_tasks(db: Session = Depends(get_db)):
    return controller.all_tasks(db)

@task_router.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body: TaskSchema, db :Session = Depends(get_db)):
    return controller.create_tasks(body, db)

@task_router.put("/update/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def update_tasks(body: UpdateTaskSchema, task_id: int, db: Session = Depends(get_db)):
    return controller.update_tasks(body, task_id, db)

@task_router.delete("/delete/{task_id}", response_model=None, status_code=status.HTTP_200_OK)
def delete_tasks(task_id: int, db: Session = Depends(get_db)):
    return controller.delete_tasks(task_id, db)
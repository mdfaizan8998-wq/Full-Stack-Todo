from fastapi import APIRouter, status, HTTPException,Depends
from Backend.src.tasks.schemas import TaskSchema, TaskResponseSchema, UpdateTaskSchema
from Backend.src.utils.db import get_db
from sqlmodel import Session
from Backend.src.tasks import controller
from Backend.src.users.controller import is_auth
from Backend.src.users.models import Users


rout = APIRouter(tags=["Tasks"])

@rout.get("/task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def one_task(task_id:int, db :Session = Depends(get_db), user: Users = Depends(is_auth)):
    return controller.one_task(task_id, db, user)

@rout.get("/tasks",response_model=list[TaskResponseSchema], status_code=status.HTTP_200_OK)
def all_tasks(db:Session = Depends(get_db), user: Users = Depends(is_auth)):
    return controller.all_tasks(db, user)

@rout.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create(body:TaskSchema, db: Session = Depends(get_db), user: Users = Depends(is_auth)):
    return controller.create(body, db, user)


@rout.put("/update/{task_id}",response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(body:UpdateTaskSchema, task_id:int, db:Session = Depends(get_db), user: Users = Depends(is_auth)):
    return controller.update_task(body,task_id, db, user)


@rout.delete("/delete/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:Session = Depends(get_db), user: Users = Depends(is_auth)):
    return controller.delete_task(task_id, db, user)
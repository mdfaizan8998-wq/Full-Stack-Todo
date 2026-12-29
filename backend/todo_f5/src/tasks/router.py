from fastapi import APIRouter,Depends,status,HTTPException
from sqlalchemy.orm import Session
from src.tasks.schemas import TaskSchema,TaskResponseSchema, UpdateTaskSchema
from src.utils.db import get_db
from src.tasks import controller
from typing import List
from src.users.controller import is_auth
from src.users.models import Users

router = APIRouter(tags=["Tasks"])


@router.get("/task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def task_by_id(task_id:int, db:Session = Depends(get_db)):
    return controller.task_by_id(task_id, db)


@router.get("/all_tasks", response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def all_tasks(db:Session = Depends(get_db)):
    return controller.all_tasks(db)
# @router.get("/all_tasks", response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
# def all_tasks(db:Session = Depends(get_db), user:Users = Depends(is_auth)):
#     return controller.all_tasks(db,user)

@router.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body: TaskSchema, db:Session = Depends(get_db)):
    return controller.create_task(body, db)

@router.put("/update/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(task_id:int, body:UpdateTaskSchema, db:Session = Depends(get_db)):
    return controller.update_task(task_id, body, db)

@router.delete("/delete/{task_id}",response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:Session = Depends(get_db)):
    return controller.delete_task(task_id, db)
# @router.delete("/delete/{task_id}",response_model=None, status_code=status.HTTP_204_NO_CONTENT)
# def delete_task(task_id:int, db:Session = Depends(get_db),user:Users = Depends(is_auth)):
#     return controller.delete_task(task_id, db,user)
from fastapi import HTTPException, status
from src.tasks.schemas import TaskSchema,UpdateTaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import Tasks






def task_by_id(task_id: int, db: Session):
    task = db.query(Tasks).filter(Tasks.id == task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task with id {task_id} not found")
    
    return task

def all_tasks(db:Session):
    all_tasks = db.query(Tasks).all()

    if not all_tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No tasks found")


    return all_tasks

def create_tasks(body: TaskSchema, db: Session):
    task = Tasks(
        title = body.title,
        description = body.description,
        status = body.status,
        priority = body.priority,
        due_date = body.due_date
    
    )
    db.add(task)
    db.commit()
    db.refresh(task)


    return task


def update_tasks(body: UpdateTaskSchema, task_id: int, db:Session):
    task =db.query(Tasks).filter(Tasks.id == task_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task with id {task_id} not found")
    

    update_task = body.model_dump(exclude_unset = True)

    for key, value in update_task.items():
        setattr(task, key, value)


        db.commit()
        db.refresh(task)

    return task


def delete_tasks(task_id: int, db: Session):
    task = db.query(Tasks).filter(Tasks.id == task_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task with id {task_id} not found")
    
    db.delete(task)
    db.commit()

    return None
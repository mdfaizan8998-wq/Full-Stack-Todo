from Backend.src.tasks.schemas import TaskSchema, UpdateTaskSchema
from sqlmodel import Session
from Backend.src.tasks.models import Tasks
from Backend.src.tasks.models import Tstatus, TPriority
from fastapi import FastAPI,status,HTTPException
from Backend.src.users.models import Users



def one_task(task_id: int, db:Session, user:Users):

    task = db.query(Tasks).filter(Tasks.id == task_id, Tasks.user_id == user.id).first()

   
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not Found with this Id")
    return task

def all_tasks(db:Session, user:Users):

    task = db.query(Tasks).filter(Tasks.user_id == user.id).all()
    

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="There is no tasks")
    
    return task


def create(body:TaskSchema, db:Session, user: Users):

    new_task = Tasks(
        title = body.title,
        description = body.description,
        status = body.status,
        priority = body.priority,
        user_id = user.id

    )


    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task



def update_task(body: UpdateTaskSchema, task_id : int, db: Session, user: Users):

    task = db.query(Tasks).filter(Tasks.id == task_id, Tasks.user_id == user.id).first() # pyright: ignore[reportArgumentType]

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Task Not Found")
    
    update_task = body.model_dump(exclude_unset=True)

    for key , value in update_task.items():
        setattr(task,key, value)

    
    db.commit()
    db.refresh(task)

    return task

def delete_task(task_id: int, db:Session, user: Users):

    task = db.query(Tasks).filter(Tasks.id == task_id, Tasks.user_id == user.id).first()


    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    db.delete(task)
    db.commit()
    

    return None
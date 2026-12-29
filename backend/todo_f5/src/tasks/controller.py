from src.tasks.schemas import TaskSchema,UpdateTaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import Task
from fastapi import HTTPException,status
from src.users.models import Users



def task_by_id(task_id:int, db:Session):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    return task
# def task_by_id(task_id:int, db:Session, user:Users):
#     task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()
#     if not task:
#         raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Task not found")
    
#     return task



def all_tasks(db:Session):
    tasks = db.query(Task).order_by(Task.id.desc()).all()
   
    if not tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No tasks found")

    return tasks
# def all_tasks(db:Session, user:Users):
#     tasks = db.query(Task).filter(Task.user_id == user.id).all()
   
#     if not tasks:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No tasks found")

#     return tasks

def create_task(body: TaskSchema, db:Session):

    task = Task(
        title = body.title,
        description = body.description,
        status = body.status,
        priority = body.priority,
        category = body.category,
        due_date = body.due_date,
        tags = body.tags,

    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task
# def create_task(body: TaskSchema, db:Session, user:Users):

#     task = Task(
#         title = body.title,
#         description = body.description,
#         status = body.status,
#         priority = body.priority,
#         category = body.category,
#         due_date = body.due_date,
#         tags = body.tags,
#         user_id = user.id

#     )

#     db.add(task)
#     db.commit()
#     db.refresh(task)

#     return task

def update_task(task_id:int, body: UpdateTaskSchema, db:Session):

    task = db.query(Task).filter(Task.id == task_id).first()


    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    update_task = body.model_dump(exclude_unset = True)

    for key, value in update_task.items():
        setattr(task, key ,value)

    db.commit()
    db.refresh(task)

    return task
# def update_task(task_id:int, body: UpdateTaskSchema, db:Session, user:Users):

#     task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()


#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")

#     update_task = body.model_dump(exclude_unset = True)

#     for key, value in update_task.items():
#         setattr(task, key ,value)

#     db.commit()
#     db.refresh(task)

#     return task

def delete_task(task_id:int, db:Session):

    task = db.query(Task).where(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(task)
    db.commit()

    return None
# def delete_task(task_id:int, db:Session,user:Users):

#     task = db.query(Task).where(Task.id == task_id, Task.user_id == user.id).first()

#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")
    
#     db.delete(task)
#     db.commit()

#     return None
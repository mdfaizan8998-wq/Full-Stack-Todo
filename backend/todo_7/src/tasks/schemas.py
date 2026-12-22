from pydantic import BaseModel
from Backend.src.tasks.models import Tstatus,TPriority

class TaskSchema(BaseModel):
    title : str
    description : str | None = None
    status :Tstatus
    priority : TPriority

class TaskResponseSchema(BaseModel):
    id : int
    title : str
    description : str | None = None
    status :Tstatus
    priority : TPriority
    

class UpdateTaskSchema(BaseModel):
    title : str | None = None
    description : str | None = None
    status :Tstatus | None = None
    priority : TPriority | None = None
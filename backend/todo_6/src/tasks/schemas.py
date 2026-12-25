from pydantic import BaseModel
from src.tasks.models import Tstatus, Tpriority

from datetime import datetime

class TaskSchema(BaseModel):
    title : str
    description : str | None = None
    status : Tstatus
    priority : Tpriority
    due_date : datetime | None = None

class TaskResponseSchema(BaseModel):
    id : int
    title : str
    description : str | None = None
    status : Tstatus
    priority : Tpriority
    due_date : datetime | None = None




class UpdateTaskSchema(BaseModel):
    title : str | None = None
    description : str | None = None
    status : Tstatus    | None = None
    priority : Tpriority | None = None
    due_date : datetime | None = None
from pydantic import BaseModel
from src.tasks.models import Tstatus, Tpriority, Tcategory, Tags
from datetime import datetime

class TaskSchema(BaseModel):
    title : str
    description : str | None = None
    status : Tstatus
    priority : Tpriority
    category : Tcategory
    due_date : datetime | None
    tags : Tags | None



class TaskResponseSchema(BaseModel):
    id: int
    title : str
    description : str | None = None
    status : Tstatus
    priority : Tpriority
    category : Tcategory
    due_date : datetime | None
    tags : Tags | None
    user_id : int | None = None



class UpdateTaskSchema(BaseModel):
    id : int
    title : str | None = None
    description : str | None = None
    status : Tstatus | None = None
    priority : Tpriority | None = None
    category : Tcategory | None = None
    due_date : datetime | None = None
    tags : Tags | None = None

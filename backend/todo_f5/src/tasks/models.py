from sqlalchemy import Column, Integer, String, Boolean,DateTime, ForeignKey
from src.utils.db import Base
from enum import Enum
from sqlalchemy import Enum as sqlEnum
from datetime import datetime


class Tstatus(str, Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In_Progress"
    COMPLETED = "Completed"

class Tpriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class Tcategory(str, Enum):
    WORK = "Work"
    PERSONAL = "Personal"
    SHOPPING = "Shopping"
    OTHERS = "Others"

class Tags(str, Enum):
    IMPORTANT = "Important"
    URGENT = "Urgent"
    CONFIDENTIAL = "Confidential"


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable = False)
    description = Column(String, nullable = True)

    status = Column(sqlEnum(Tstatus), default = Tstatus.PENDING)
    priority = Column(sqlEnum(Tpriority), default = Tpriority.MEDIUM)

    category = Column(sqlEnum(Tcategory), default = Tcategory.PERSONAL)
    due_date = Column(DateTime, nullable = True)

    tags = Column(sqlEnum(Tags), nullable = True, default = Tags.IMPORTANT)

    created_at = Column(DateTime, default = datetime.utcnow)
    updated_at = Column(DateTime, nullable = True, onupdate = datetime.utcnow)

    user_id = Column(Integer,ForeignKey("users.id", ondelete = "CASCADE"))

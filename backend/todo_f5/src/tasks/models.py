from sqlalchemy import Column, Integer, String, Boolean,DateTime, ForeignKey
from src.utils.db import Base
from enum import Enum
from sqlalchemy import Enum as sqlEnum
from datetime import datetime


class Tstatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"

class Tpriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

class Tcategory(str, Enum):
    WORK = "WORK"
    PERSONAL = "PERSONAL"
    SHOPPING = "SHOPPING"
    OTHERS = "OTHERS"

class Tags(str, Enum):
    IMPORTANT = "IMPORTANT"
    URGENT = "URGENT"
    CONFIDENTIAL = "CONFIDENTIAL"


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

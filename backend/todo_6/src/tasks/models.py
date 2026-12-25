from src.utils.db import Base
from sqlalchemy import Column, String, Integer
from enum import Enum
from sqlalchemy import Enum as SQLEnum,DateTime
from datetime import datetime,timedelta



class Tstatus(str, Enum):
    PENDING     =    "PENDING"
    IN_PROGRESS =    "IN_PROGRESS"
    COMPLETED   =    "COMPLETED"

class Tpriority(str, Enum):
    LOW       =     "LOW"
    MEDIUM    =     "MEDIUM"
    HIGH      =     "HIGH"




class Tasks(Base):
    __tablename__ = "tasks"

    id            =      Column(Integer, primary_key = True, index = True)

    title         =      Column(String, nullable = False)
    description   =      Column(String, nullable = True)

    status        =      Column(SQLEnum(Tstatus), default=Tstatus.PENDING)
    priority      =      Column(SQLEnum(Tpriority), default=Tpriority.MEDIUM)

    due_date      =      Column(DateTime,nullable=True, default=datetime.utcnow() + timedelta(days=1))

    created_at    =      Column(DateTime, default=datetime.utcnow)
    updated_at    =      Column(DateTime, nullable=True, onupdate=datetime.utcnow)


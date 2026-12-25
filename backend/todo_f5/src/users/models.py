from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import Session
from src.utils.db import Base
from datetime import datetime
from sqlalchemy import DateTime

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable = False)
    username = Column(String,nullable=False, unique=True, index=True)
    email = Column(String, nullable=False, unique=True, index=True)
    hashed_password = Column(String)


    Acc_Created_at = Column(DateTime, default = datetime.utcnow)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default = True)
    last_login = Column(DateTime, default = datetime.utcnow)


    
class PUsers(Base):
    __tablename__ = "pusers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable = False)
    username = Column(String,nullable=False, unique=True, index=True)
    email = Column(String, nullable=False, unique=True, index=True)
    hashed_password = Column(String)


    otp = Column(String, nullable = False)
    
from sqlalchemy import Column, String, Integer,Boolean, DateTime
from src.utils.db import Base
from datetime import datetime
from enum import Enum
from sqlalchemy import Enum as SQLEnum

class TGender(str, Enum):
    Male = "Male"
    Female = "Female"
    Other = "Other"


class Users(Base):
    __tablename__ = "users"

    id            =      Column(Integer, primary_key = True, index = True)

    fullname          =      Column(String, nullable = False)

    username      =      Column(String, nullable = False)
    email         =      Column(String, unique = True, nullable = False)
    password      =      Column(String, nullable = False)
    gender        =      Column(SQLEnum(TGender), nullable = False)

    mobile_number =      Column(String, unique = True, nullable = False)
    created_at    =      Column(DateTime, default=datetime.utcnow)
    is_active     =      Column(Boolean, default=True)
    is_verified   =      Column(Boolean, default=True)

    updated_at    =      Column(DateTime, nullable=True, onupdate=datetime.utcnow)
    password_reset_token = Column(String, nullable=True, default=True)
  


class PUsers(Base):
    __tablename__ = "pusers"

    id            =      Column(Integer, primary_key = True, index = True)

    fullname          =      Column(String, nullable = False)

    username      =      Column(String, nullable = False)
    email         =      Column(String, unique = True, nullable = False)
    password      =      Column(String, nullable = False)
    gender        =      Column(SQLEnum(TGender), nullable = False)
    mobile_number =      Column(String, unique = True, nullable = False)
    created_at    =      Column(DateTime, default=datetime.utcnow)
    otp           =      Column(String, nullable=False)
from fastapi import FastAPI
from Backend.src.utils.db import engine1,engine2
from sqlmodel import SQLModel
from Backend.src.utils.db import create_db, create_udb
from Backend.src.tasks.router import rout
from Backend.src.users.router import router
from Backend.src.implementation.router import ask




app = FastAPI(title= "Task Management App")



create_db()
create_udb()

app.include_router(router)
app.include_router(rout)
app.include_router(ask)
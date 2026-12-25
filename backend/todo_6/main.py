from fastapi import FastAPI
from src.tasks.models import Tasks
from src.users.models import Users
from src.users.models import PUsers
from src.utils.db import Base, engine
from src.tasks.router import task_router
from src.users.router import router 
from src.Ai.router import route


app = FastAPI(title="AI-Task Management API", description="API for managing tasks with the help of GenAI", version="1.0.0")

# Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


app.include_router(task_router)
app.include_router(router)
app.include_router(route)
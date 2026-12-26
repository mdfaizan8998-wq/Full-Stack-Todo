from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.tasks.models import Tasks
from src.users.models import Users
from src.users.models import PUsers
from src.utils.db import Base, engine
from src.tasks.router import task_router
from src.users.router import router 
from src.Ai.router import route


app = FastAPI(title="AI-Task Management API", description="API for managing tasks with the help of GenAI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


app.include_router(task_router)
app.include_router(router)
app.include_router(route)
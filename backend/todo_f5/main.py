from fastapi import FastAPI
from src.utils.db import engine, Base
from src.tasks.router import router
from src.users.router import race
from src.AI_Implement_Copy.router import ai
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Task Management API", description="API for managing tasks", version="1.0.0")
Base.metadata.create_all(engine)
origins = [
    "http://localhost:3000",
    "http://localhost:3001",
        # "http://localhost:5501",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Live server ke origins ko allow kiya
    allow_credentials=True,
    allow_methods=["*"],    # GET, POST, PUT, DELETE sab allow karega
    allow_headers=["*"],    # Authorization aur content-type headers allow karega
)

app.include_router(race)
app.include_router(router)
app.include_router(ai)

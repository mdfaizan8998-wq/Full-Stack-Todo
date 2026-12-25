from fastapi import APIRouter,status, HTTPException,Depends

from src.Ai.schemas import AiSchema
from src.Ai import controller
from src.users.controller import is_auth
from src.users.models import Users
from src.utils.db import get_db
from sqlalchemy.orm import Session



route = APIRouter(tags = ["Ai"])

@route.post("/ai", status_code=status.HTTP_201_CREATED)
def chatbot (body:AiSchema, db:Session = Depends(get_db)):
    return controller.chatbot(body, db)
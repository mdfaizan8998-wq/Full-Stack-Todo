from src.AI_Implement.Schemas import schema
from fastapi import APIRouter,status, HTTPException, Depends
from src.utils.db import get_db
from src.users.controller import is_auth
from sqlalchemy.orm import Session
from src.AI_Implement import controller
from src.users.models import Users



ai = APIRouter(tags=["AI-Tasks Management"])


@ai.post("/ai", status_code=status.HTTP_201_CREATED)
def automate_tasks(body:schema, db:Session = Depends(get_db), user:Users = Depends(is_auth)):
    return controller.automate_tasks(body,db,user)
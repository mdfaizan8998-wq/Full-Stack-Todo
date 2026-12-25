from fastapi import APIRouter, Depends, status,Request
from sqlalchemy.orm import Session
from src.users import controller
from src.users.schemas import UserSchema, VerifyEmail,ResponseSchema,LoginSchema
from src.utils.db import get_db

race = APIRouter(tags = ["Authorization"])

@race.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(body: UserSchema, db: Session = Depends(get_db)):
    return await controller.register_user(body, db)

@race.post("/verify", status_code=status.HTTP_200_OK)
async def verify_user(body: VerifyEmail, db: Session = Depends(get_db)):
    return await controller.verify_user(body, db)


@race.post("/login", status_code=status.HTTP_200_OK)
def login(body:LoginSchema, db:Session = Depends(get_db)):
    return controller.login(body, db)

@race.get("/is_auth", response_model=ResponseSchema, status_code=status.HTTP_200_OK)
def is_auth(request:Request, db:Session = Depends(get_db)):
    return controller.is_auth(request,db)
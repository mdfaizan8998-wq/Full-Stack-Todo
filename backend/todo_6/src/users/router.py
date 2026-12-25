from fastapi import APIRouter, Depends, HTTPException, status,Request
from src.utils.db import get_db
from src.users.schemas import RegisteredSchema, VerifyUser,LoginShcema,ResponseSchema
from src.users import controller
from sqlalchemy.orm import Session


router = APIRouter(tags=["Registeration & Verification"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(body: RegisteredSchema, db:Session = Depends(get_db)):
    return await controller.register_user(body, db)

@router.post("/verify", status_code=status.HTTP_200_OK)
def verify_user(body: VerifyUser, db:Session = Depends(get_db)):
    return controller.verify_user(body, db)

@router.post("/login", status_code=status.HTTP_200_OK)
def login(body:LoginShcema, db:Session = Depends(get_db)):
    return controller.login(body,db)

@router.get("/is_auth", response_model=ResponseSchema, status_code=status.HTTP_200_OK)
def is_auth(request:Request, db:Session = Depends(get_db)):
    return controller.is_auth(request, db)
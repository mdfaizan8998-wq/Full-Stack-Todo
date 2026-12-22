from fastapi import APIRouter, HTTPException,status, Depends,Request
from  Backend.src.users.schemas import LoginSchema,UserSchema, UserResponseSchema
from sqlmodel import Session
from Backend.src.utils.db import get_udb
from Backend.src.users import controller

router = APIRouter(tags=["Authorization"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(body:UserSchema, db:Session = Depends(get_udb)):
    return controller.register(body, db)


@router.post("/login", status_code=status.HTTP_200_OK)
def login(body:LoginSchema, db:Session = Depends(get_udb)):
    return controller.login(body, db)

@router.get("/is_auth", response_model= UserResponseSchema, status_code=status.HTTP_200_OK)
def is_auth(request:Request, db:Session = Depends(get_udb)):
    return controller.is_auth(request, db)
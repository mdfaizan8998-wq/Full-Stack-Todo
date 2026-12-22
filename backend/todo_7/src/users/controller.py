from Backend.src.users.schemas import UserSchema,LoginSchema
from sqlmodel import Session
from Backend.src.users.models import Users
from fastapi import HTTPException, status, Request, Depends
from pwdlib import PasswordHash
from Backend.src.utils.setting import settings
import jwt 
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta
from Backend.src.utils.db import get_udb



password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def register(body:UserSchema, db:Session):
    is_user = db.query(Users).filter(Users.email == body.email).first()
    if is_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User Already Exists")
    
    hash_password = get_password_hash(body.password)

    print(hash_password)
    new_user = Users(
        name =  body.name,
        username = body.username,
        email = body.email,
        hash_password = hash_password

    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"msg": "Registration Completed"}


def login(body:LoginSchema, db:Session):

    is_user = db.query(Users).filter(Users.email == body.email).first()

    if not is_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "User Not Found, Please Register first")
    

    if not verify_password(body.password, is_user.hash_password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Wrong Password")
    
    exp_time = datetime.utcnow() + timedelta(minutes=settings.EXP_TIME)
    token = jwt.encode({"_id":is_user.id, "exp":exp_time}, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return {"token": token}

def is_auth(request:Request , db:Session = Depends(get_udb)):
    print(request.headers)
    print(request)
        
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authorization header missing")
        
        token = token.split(" ")[-1]

        data = jwt.decode(token, settings.SECRET_KEY, algorithms=settings.ALGORITHM)

        user_id = data.get("_id")

        is_user = db.query(Users).filter(Users.id == user_id).first()

        if not is_user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="You are Unauthorized")
        
        return is_user
    except  InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are Unauthorized")
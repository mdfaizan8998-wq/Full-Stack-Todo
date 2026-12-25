from src.users.schemas import RegisteredSchema, VerifyUser, LoginShcema, ResponseSchema
from fastapi import APIRouter, Depends, HTTPException, status,Request
from sqlalchemy.orm import Session
from src.users.models import Users, TGender,PUsers
import random
from pwdlib import PasswordHash
from src.utils.mail import send_email
import json
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.settings import settings
from datetime import datetime,timedelta
from src.utils.db import get_db

# for hashing password
password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

#for verification of password
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

async def register_user(body: RegisteredSchema, db: Session):
    # Check if the email already exists in the database
    existing_user = db.query(Users).filter(Users.email == body.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    
    otp = str(random.randint(100000, 999999))  # Generate a random 6-digit OTP
    hash_password = get_password_hash(body.password)  # Hash the password using pwdlib
    
    unverified_user = db.query(PUsers).filter(PUsers.email == body.email).first()

    if unverified_user:
        unverified_user.fullname = body.fullname
        unverified_user.username = body.username
        unverified_user.password  = hash_password
        unverified_user.mobile_number = body.mobile_number
        unverified_user.gender = body.gender 
        unverified_user.otp      = otp

    
    else:
        new_user = PUsers(
            fullname = body.fullname,
            username = body.username,
            email = body.email,
            password = hash_password,
            gender = body.gender,
            mobile_number = body.mobile_number,
            otp = otp
        )


        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    db.commit()

    await send_email([body.email],f"Your OTP is: {otp}", body.fullname)
    return {"message": f"Your Verification Code Has Been Sent To Your Email: {body.email}. Please Verify Your Email Within 10 Minutes."}


def verify_user(body: VerifyUser, db: Session):

    user_data = db.query(PUsers).filter(PUsers.email == body.email).first()
    if not user_data:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Please Register first!")
    


    user = db.query(Users).filter(Users.email == body.email).first()

    if user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already verified")

    if user_data.otp != body.otp:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid OTP. Please try again.")
    
    new_user = Users(
        fullname=user_data.fullname,
        username=user_data.username,
        email=user_data.email,
        password=user_data.password,
        gender=user_data.gender,
        mobile_number=user_data.mobile_number
    
    )

    db.add(new_user)
    db.delete(user_data)
    db.commit()
    
    db.refresh(new_user)

    return {"message": "Account verified and registered successfully."}

def login(body: LoginShcema, db:Session):
    is_user = db.query(Users).filter(Users.email == body.email).first()

    if not is_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found. Please register first.")
    
    if not verify_password(body.password, is_user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You have Enter Wrong Password")

    exp_time = datetime.now() + timedelta(minutes=settings.EXP_TIME)
    token = jwt.encode({"_id":is_user.id, "exp":exp_time},  settings.SECRET_KEY , algorithm = settings.ALGORITHM)
    print("Current:", datetime.now())
    print("Expiry :", exp_time)
    
    return{"token": token}


def is_auth(request:Request, db:Session = Depends(get_db)):
        
    try:

        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You didn't Enter a token")
        token = token.split(" ")[-1]
        print("Current Time:", datetime.now())

        data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = data.get("_id")
        print(jwt.decode(token, options={"verify_signature": False}))
        
        is_user = db.query(Users).filter(Users.id == user_id).first()
        if not is_user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are Unauthorized,Incorrect Token")
        return is_user
    
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Token")
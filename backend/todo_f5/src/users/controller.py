from src.users.schemas import UserSchema, VerifyEmail,LoginSchema
from sqlalchemy.orm import Session
from fastapi import HTTPException, status,Request,Depends
from src.users.models import Users,PUsers
import random
from src.utils.send_otp_by_mail import send_OTP
from src.utils.email import send_Email
from pwdlib import PasswordHash
from src.utils.settings import settings
from datetime import datetime,timedelta
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.db import get_db

password_hash = PasswordHash.recommended()



def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)




async def register_user(body: UserSchema, db: Session):

    otp = str(random.randint(100000, 999999))

    user = db.query(Users).filter(Users.email == body.email).first()

    if user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    
    password = get_password_hash(body.password)
    unverified_user = db.query(PUsers).filter(PUsers.email == body.email).first()

    if unverified_user:
        unverified_user.name = body.name
        unverified_user.username = body.username
        unverified_user.email = body.email
        unverified_user.hashed_password =password
        unverified_user.otp = otp

    else:
        new_user = PUsers(
            name=body.name,
            username=body.username,
            email=body.email,
            hashed_password=password,
            otp=otp
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    db.commit()

    # Send OTP to user's email
    await send_OTP([body.email], f"Your OTP is: {otp}", body)

    return {"message": "OTP has been sent to you registered email."} 
    

async def verify_user(body: VerifyEmail, db: Session):
    
    unverified_user = db.query(PUsers).filter(PUsers.email == body.email).first()

    if not unverified_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Account already verified")
   
   
    if unverified_user.otp != body.otp:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid OTP")

    # Move user from unverified to verified
    verified_user = Users(
        name=unverified_user.name,
        username=unverified_user.username,
        email=unverified_user.email,
        hashed_password=unverified_user.hashed_password
    )

    db.add(verified_user)
    db.delete(unverified_user)
    db.commit()
     
    await send_Email([verified_user.email], verified_user.name)

    return {"message": "User verified successfully"}


def login(body: LoginSchema, db: Session):
    user = db.query(Users).filter(Users.email == body.email).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password")

    exp_time = datetime.now() + timedelta(minutes=int(settings.EXP_TIME))

    token = jwt.encode({"_id": user.id, "exp":exp_time}, settings.SECRET_KEY, settings.ALGORITHM)


    return {"token":token}


def is_auth(request:Request, db:Session = Depends(get_db)):
        

    try:
        token = request.headers.get("Authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authorization header missing")

        token = token.split(" ")[-1]

        decode = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
        user_id = decode.get("_id")

        is_user = db.query(Users).filter(Users.id == user_id).first()
        if not is_user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail ="you are Unauthorized")
        
        return (is_user)
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Token")

from pydantic import BaseModel , EmailStr
from typing import Optional



class UserSchema(BaseModel):

    name : str
    username : str
    email : EmailStr
    password : str


class VerifyEmail(BaseModel):
    name : str | None = None
    email : EmailStr
    otp : str

class ResponseSchema(BaseModel):
    id : int
    name : str
    username : str
    email : EmailStr
    

class LoginSchema(BaseModel):
    email : EmailStr
    password : str
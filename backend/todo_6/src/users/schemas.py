from pydantic import BaseModel,EmailStr
from src.users.models import TGender

class RegisteredSchema(BaseModel):
    fullname : str
    username : str
    email : EmailStr
    password : str
    gender : TGender
    mobile_number : str


class VerifyUser(BaseModel):
    email : EmailStr
    otp : str

class LoginShcema(BaseModel):
    email: EmailStr
    password : str

class ResponseSchema(BaseModel):
    fullname : str
    username : str
    email : EmailStr
    gender : TGender


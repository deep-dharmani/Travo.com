from pydantic import BaseModel,EmailStr,Field
from typing import Literal
class userschema(BaseModel):
    name:str=Field(min_length=3,max_length=20)
    password:str=Field(min_length=8)
    email:EmailStr
    role:str

class final_signup_schema(BaseModel):
    verified_password:str
    confirm_email:EmailStr
class tokenmodel(BaseModel):
    name:str
    email:str

class signinschema(BaseModel):
    account_name:str
    account_password:str

class forgotschema(BaseModel):
    verified_password:str
    confirm_name:str
from pydantic import BaseModel,EmailStr,Field
class userschema(BaseModel):
    name:str=Field(min_length=3,max_length=20)
    password:str=Field(min_length=8)
    email:EmailStr
    role:str

class email_verificationschema(BaseModel):
    verified_password:int
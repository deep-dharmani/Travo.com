from pydantic import BaseModel,EmailStr,Field
from typing import Literal
class userschema(BaseModel):
    name:str=Field(min_length=3,max_length=20)
    password:str=Field(min_length=8)
    email:EmailStr
    role:str

class loginschema(BaseModel):
    account_name:str=" "
    password:str=" "
    want_delete:Literal["yes","YES","Yes","YEs","yEs","yES","yeS","not"]="not"
class tokenmodel(BaseModel):
    name:str
    email:str
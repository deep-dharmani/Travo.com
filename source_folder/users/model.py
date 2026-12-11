from sqlalchemy import Integer,String,Column,Enum,DateTime
from sqlalchemy.sql import func
from source_folder.utils.db import base
import enum
class user_role(enum.Enum):
    owner="owner"
    passenger="passenger"
class usermodel(base):
    __tablename__="All_users"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    hash_password=Column(String,nullable=False)
    email=Column(String)
    role=Column(Enum(user_role),nullable=False)
    created=Column(DateTime(timezone=True),server_default=func.now())
from sqlalchemy import Integer,String,Column,DateTime
from sqlalchemy.sql import func
from source_folder.utils.db import base
class usermodel(base):
    __tablename__="All_users"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    hash_password=Column(String,nullable=False)
    email=Column(String)
    role=Column(String,nullable=False)
    created=Column(DateTime(timezone=True),server_default=func.now())
from sqlalchemy import Integer,String,Column,DateTime,Boolean
from sqlalchemy.sql import func
from source_folder.utils.db import base
from datetime import datetime,timezone,timedelta
class usermodel(base):
    __tablename__="All_users_not_verified"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    hash_password=Column(String,nullable=False)
    email=Column(String)
    role=Column(String,nullable=False)
    created=Column(DateTime(timezone=True),server_default=func.now())
    email_verified=Column(Boolean)
class OTPmodel(base):
    __tablename__="All_OTP"
    id =Column(Integer,primary_key=True,index=True)
    email=Column(String(255),nullable=False,unique=True)
    otp_hash=Column(String(255),nullable=False)
    expires_at = Column(DateTime(timezone=True),nullable=False)

class Verified_users(base):
    __tablename__="All_verified_users"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    hash_password=Column(String,nullable=False)
    email=Column(String)
    role=Column(String,nullable=False)
    created=Column(DateTime(timezone=True),server_default=func.now())
    email_verified=Column(Boolean)
    bussiness=Column(String)
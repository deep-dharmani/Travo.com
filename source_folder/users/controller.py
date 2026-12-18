from fastapi import HTTPException,Request,BackgroundTasks,Depends
from sqlalchemy.orm import Session
from source_folder.users.model import usermodel,OTPmodel,Verified_users
from source_folder.users import schemas
from source_folder.utils import mail
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
import secrets
import string
from source_folder.utils.settings import final_setting
from datetime import datetime,timezone,timedelta
from source_folder.utils.db import get_db

password_hash=PasswordHash.recommended()
def get_hash_password(password):
    return password_hash.hash(password)
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


async def singup(body:schemas.userschema,bg_task:BackgroundTasks,db:Session):
    code=''.join(secrets.choice(string.digits)for _ in range(6))
    is_name_exisit=db.query(Verified_users).filter(Verified_users.name==body.name).first()
    if is_name_exisit:
        raise HTTPException(400,"Account with this name allready exisist try another name")
    is_email_exisist=db.query(Verified_users).filter(Verified_users.email==body.email).count()
    if is_email_exisist > 3:
        raise HTTPException(400,f"Account limit for that email allready completed")
    otp_proccess=db.query(OTPmodel).filter(OTPmodel.email==body.email).first()
    if otp_proccess:
        db.delete(otp_proccess)
        db.commit()
        raise HTTPException(400,f"OTP of that email:{body.email} is already in proccess")
    hash_otp=get_hash_password(code)
    otp=OTPmodel(email=body.email,otp_hash=hash_otp,expires_at=datetime.now(timezone.utc) + timedelta(minutes=10))
    db.add(otp)
    db.commit()
    db.refresh(otp)
    bg_task.add_task(mail.simple_send,[body.email],body.name,code)
    hash_password=get_hash_password(body.password)
    user=usermodel(
        name=body.name,
        email=body.email,
        hash_password=hash_password,
        role=body.role,
        email_verified=False
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"msg": f"we sent verfication code on email:{body.email}"}


def final_signup(body:schemas.final_signup_schema,db:Session):
    otp_info=db.query(OTPmodel).filter(OTPmodel.email==body.confirm_email).first()
    if not otp_info:
        raise HTTPException(400,"Please enter correct email or try again for sign in from back")
    account_info=db.query(usermodel).filter(usermodel.email==otp_info.email,usermodel.email_verified==False).first()
    if datetime.now(timezone.utc) > otp_info.expires_at:
        db.delete(account_info)
        db.delete(otp_info)
        db.commit()
        return {"massege":"Your OTP has been expired"}
    if not verify_password(body.verified_password,otp_info.otp_hash):
        raise HTTPException(400,f"OTP is wrong you have time remains :{otp_info.expires_at-datetime.now(timezone.utc)}")
    verified_user=Verified_users(
        name=account_info.name,
        email=account_info.email,
        hash_password=account_info.hash_password,
        role=account_info.role,
        email_verified=True,
        bussiness=None
    )
    db.add(verified_user)
    db.delete(otp_info)
    db.delete(account_info)
    db.commit()
    db.refresh(verified_user)
    access=create_token_access(verified_user.id)
    return {"msg":"Succesfully account created...","access":access}

def signin(body:schemas.signinschema,db:Session):
    account_info=db.query(Verified_users).filter(Verified_users.name==body.account_name).first()
    if not account_info:
        raise HTTPException(404,detail=f"There is no any account with {body.account_name}")
    if not verify_password(body.account_password,account_info.hash_password):
        raise HTTPException(400,detail=f"Wrong password is entered for {body.account_name}")
    access=create_token_access(account_info.id)
    return {"msg":"Successfully signed in...","access":access}

def forgot(body:schemas.forgotschema,db:Session):
    account=db.query(Verified_users).filter(Verified_users.name==body.confirm_name).first()
    otp_info=db.query(OTPmodel).filter(OTPmodel.email==account.email).first()
    if not verify_password(body.verified_password,otp_info.otp_hash):
        raise HTTPException(400,"wrong password is entred")
    if datetime.now(timezone.utc) > otp_info.expires_at:
        db.delete(otp_info)
        db.commit()
        return {"massege":"Your OTP has been expired"}
    db.delete(otp_info)
    db.commit()
    access=create_token_access(account.id)
    return {"show_signin":True,"msg":"Successfully signed in...","access":access}

def create_token_access(user_id:int):
    pay_load={"sub":str(user_id)}
    return jwt.encode(pay_load,final_setting.SECRET_KEY,final_setting.ALGORITHM)

def authenticate(request:Request,db:Session=Depends(get_db)):
    try:
        token = request.cookies.get("access_token")
        if not token:
            raise HTTPException(401,"You are unauthorized")
        data=jwt.decode(token,final_setting.SECRET_KEY,[final_setting.ALGORITHM])
        user_id=int(data.get("sub"))
        user=db.query(Verified_users).filter(Verified_users.id==user_id).first()
        return user
    except InvalidTokenError:
        raise HTTPException(401,"you are unauthorized")
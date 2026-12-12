from fastapi import HTTPException,Request,Header,BackgroundTasks
from sqlalchemy.orm import Session
from source_folder.users.model import usermodel
from source_folder.users import schemas
from source_folder.utils import mail
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidKeyTypeError
import secrets
from fastapi.responses import RedirectResponse
import webbrowser
password_hash=PasswordHash.recommended()
def get_hash_password(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)
verification_code = str(secrets.randbelow(900000) + 100000)
code=verification_code
async def singup(body:schemas.userschema,bg_task:BackgroundTasks,db:Session):
    is_name_exisit=db.query(usermodel).filter(usermodel.name==body.name).first()
    if is_name_exisit:
        raise HTTPException(400,"Account with this name allready exisist try another name")
    is_email_exisist=db.query(usermodel).filter(usermodel.email==body.email).first()
    if is_email_exisist:
        raise HTTPException(400,f"This email allready exsists for another account")
    bg_task.add_task(mail.simple_send,[body.email],body.name,code)
    return  webbrowser.open("http://127.0.0.1:8000/docs#/default/email_verify_user_verify_email_post")
def email_verify(body:schemas.email_verificationschema,body2:schemas.userschema,db:Session):
    if not code==body.verified_password:
        raise HTTPException(status_code=400,detail="Password not matched")
    hash_password=get_hash_password(body2.password)
    final_user=usermodel(
        name=body2.name,
        email=body2.email,
        hash_password=hash_password,
        role=body2.role
    )
    db.add(final_user)
    db.commit()
    db.refresh(final_user)
    return {"msg":"you had been succesfully signed in..."}    
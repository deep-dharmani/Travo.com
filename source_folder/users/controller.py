from fastapi import HTTPException,Request,Header,BackgroundTasks
from sqlalchemy.orm import Session
from source_folder.users.model import usermodel
from source_folder.users import schemas
from source_folder.utils import mail
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
import secrets
from source_folder.utils.settings import final_setting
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
    bg_task.add_task(mail.simple_send,[body.email],body.name,"http://127.0.0.1:8000/docs#/default/login_user_login_travo_145_0735642431_post",body.password)
    hash_password=get_hash_password(body.password)
    final_user=usermodel(
        name=body.name,
        email=body.email,
        hash_password=hash_password,
        role=body.role
    )
    db.add(final_user)
    db.commit()
    db.refresh(final_user)
    return {"msg":f"We sent a link to {body.email} where you enter your name:{body.name} and password:{body.password} to get started with token"}
def login(body:schemas.loginschema,db:Session):
    user=db.query(usermodel).filter(usermodel.name==body.account_name).first()
    if not user:
        raise HTTPException(401,detail="you entered wrong name please check that register page again and then enter")
    if not verify_password(body.password,user.hash_password):
        raise HTTPException(401,detail="you entered wrong password please check that register page again and then enter")
    if body.want_delete.lower()=="yes":
        db.delete(user)
        db.commit()
        return{"msg":"Deleted sucessfully Thanks for confirmation"}
    token=jwt.encode({"_id":user.id},final_setting.SECRET_KEY,final_setting.ALGORITHM)
    return {"Main_Token":token}
def authenticate(request:Request,db:Session):
    try:
        key="authorization"
        token=request.headers.get(key)
        if not token:  
            raise HTTPException(401, detail=f"you are un authorized")
        token = token.split(" ")[-1]  
        data = jwt.decode(token, final_setting.SECRET_KEY, final_setting.ALGORITHM)
        user_id = data.get("_id")
        user = db.query(usermodel).filter(usermodel.id == user_id).first()  
        return user
    except:
        raise HTTPException(401, detail="Invalid token")
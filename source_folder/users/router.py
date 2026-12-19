from fastapi import APIRouter,Depends,status,Request,BackgroundTasks,HTTPException
from source_folder.users import controller
from sqlalchemy.orm import Session
from source_folder.users import schemas
from source_folder.utils.db import get_db
from source_folder.users.model import Verified_users,OTPmodel
from fastapi.templating import Jinja2Templates
from source_folder.users.controller import authenticate
from fastapi import Form
from pydantic import EmailStr
import secrets
import string
from fastapi.responses import RedirectResponse
from source_folder.utils import mail
from pwdlib import PasswordHash
from datetime import datetime,timedelta,timezone
REMEMBER_LOGIN_SECONDS = 60 * 60 * 24 * 365 * 10
user_routes=APIRouter(prefix="/user")
templates = Jinja2Templates(directory="template")
@user_routes.get("/signup")
def signup(request:Request):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={})
@user_routes.post("/signup",status_code=status.HTTP_201_CREATED)
async def signup(request:Request,bg_task:BackgroundTasks,name:str=Form(...),password:str=Form(...)\
,email:EmailStr=Form(...),role:str=Form(...),db:Session=Depends(get_db)):
    body= schemas.userschema(name=name,password=password,email=email,role=role)
    result= await controller.singup(body,bg_task,db)
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",\
context={"result":result,"show_verification":True,"confirm_email":body.email})

@user_routes.get("/final_signup_travo_145_0735642431")
def final_signup(request:Request):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={\
"show_verification":True,"confirm_email":""})
@user_routes.post("/final_signup_travo_145_0735642431",status_code=status.HTTP_200_OK)
def final_signup(request:Request,verified_password:str=Form(...),confirm_email:str=Form(...),db:Session=Depends(get_db)):
    body=schemas.final_signup_schema(verified_password=verified_password,confirm_email=confirm_email)
    result=controller.final_signup(body,db)
    response=RedirectResponse(url="/main",status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(key="access_token",value=result["access"],httponly=True,secure=False,samesite="lax",max_age=REMEMBER_LOGIN_SECONDS)
    return response

@user_routes.get("/signin")
def signin(request:Request):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={"show_signin":True})
@user_routes.post("/signin")
def signin(request:Request,account_name:str=Form(...),account_password:str=Form(...),db:Session=Depends(get_db)):
    body=schemas.signinschema(account_name=account_name,account_password=account_password)
    result=controller.signin(body,db)
    response=RedirectResponse(url="/main",status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(
    key="access_token",
    value=result["access"],
    httponly=True,
    secure=False,
    samesite="lax",
    max_age=REMEMBER_LOGIN_SECONDS
)
    return response

@user_routes.get("/signin/forgot_password")
def forgot(request:Request):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={})
@user_routes.post("/signin/forgot_password")
def forgot(request:Request,bg_task:BackgroundTasks,account_name:str=Form(...),db:Session=Depends(get_db)):
    code=''.join(secrets.choice(string.digits)for _ in range(6))
    account=db.query(Verified_users).filter(Verified_users.name==account_name).first()
    if not account:
        raise HTTPException(400,"your entered name does'nt exisist")
    code_hash=PasswordHash.recommended()
    hash_otp=code_hash.hash(code)
    otp=OTPmodel(email=account.email,otp_hash=hash_otp,expires_at=datetime.now(timezone.utc) + timedelta(minutes=10))
    db.add(otp)
    db.commit()
    bg_task.add_task(mail.code_send,[account.email],account.name,code)
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",\
context={"show_verification_forgot": True,"account_name":account_name,"msg":f"Check verfication code on {account.email}"})

@user_routes.get("/signin/forgot_password/verify")
def verify(request:Request):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={})
@user_routes.post("/signin/forgot_password/verify")
def verify(request:Request,account_name:str=Form(...),verified_password:str=Form(...),db:Session=Depends(get_db)):
    body=schemas.forgotschema(confirm_name=account_name,verified_password=verified_password)
    result=controller.forgot(body,db)
    response=RedirectResponse(url="/main",status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(key="access_token",value=result["access"],httponly=True,secure=False,samesite="lax",max_age=REMEMBER_LOGIN_SECONDS)
    return response
@user_routes.get("/signin/options")
def signinoptions(request:Request,account_name:str):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",\
context={})


@user_routes.get("/is_auth",response_model=schemas.tokenmodel)
def auth(request:Request,db:Session=Depends(get_db)):
    return controller.authenticate(request,db)
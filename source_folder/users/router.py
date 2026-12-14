from fastapi import APIRouter,Depends,status,Request,BackgroundTasks
from source_folder.users import controller
from sqlalchemy.orm import Session
from source_folder.users import schemas
from source_folder.utils.db import get_db
from source_folder.users.model import usermodel
from fastapi.templating import Jinja2Templates
from source_folder.users.controller import authenticate
from fastapi import Form
from pydantic import EmailStr
from typing import Literal

user_routes=APIRouter(prefix="/user")
templates = Jinja2Templates(directory="template")
@user_routes.get("/signup")

def signup(request:Request):
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={})

@user_routes.post("/signup",status_code=status.HTTP_201_CREATED)

async def signup(request:Request,bg_task:BackgroundTasks,name:str=Form(...),password:str=Form(...),email:EmailStr=Form(...),role:str=Form(...),db:Session=Depends(get_db)):
    body= schemas.userschema(name=name,password=password,email=email,role=role)
    result= await controller.singup(body,bg_task,db)
    return templates.TemplateResponse(request=request,name="signin_and_signup_template.html",context={"result":result})

@user_routes.get("/login_travo_145_0735642431")
def login(request:Request):
    return templates.TemplateResponse(request=request,name="login.html",context={})
@user_routes.post("/login_travo_145_0735642431",status_code=status.HTTP_200_OK)
def login(request:Request,want_delete:Literal["yes","YES","Yes","YEs","yEs","yES","yeS","not"]=Form("not"),\
account_name:str=Form(...),password:str=Form(...),db:Session=Depends(get_db)):
    body=schemas.loginschema(account_name=account_name,password=password,want_delete=want_delete)
    result=controller.login(body,db)
    return templates.TemplateResponse(request=request,name="login.html",context={"result":result})
@user_routes.get("/is_auth",response_model=schemas.tokenmodel)
def auth(request:Request,db:Session=Depends(get_db)):
    return controller.authenticate(request,db)
from fastapi import APIRouter,Depends,status,Request,BackgroundTasks
from source_folder.users import controller
from sqlalchemy.orm import Session
from source_folder.users import schemas
from source_folder.utils.db import get_db
from source_folder.users.model import usermodel
from source_folder.users.controller import authenticate
user_routes=APIRouter(prefix="/user")
@user_routes.post("/signup",status_code=status.HTTP_201_CREATED)
async def signup(body:schemas.userschema,bg_task:BackgroundTasks,db:Session=Depends(get_db)):
    return await controller.singup(body,bg_task,db)

@user_routes.post("/login_travo_145_0735642431",status_code=status.HTTP_200_OK)
def login(body:schemas.loginschema,db:Session=Depends(get_db)):
    return controller.login(body,db)

@user_routes.get("/is_auth",response_model=schemas.tokenmodel)
def auth(request:Request,db:Session=Depends(get_db)):
    return controller.authenticate(request,db)
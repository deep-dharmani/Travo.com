from fastapi import APIRouter,Depends,status,Request,BackgroundTasks
from source_folder.users import controller
from sqlalchemy.orm import Session
from source_folder.users import schemas
from source_folder.utils.db import get_db

user_routes=APIRouter(prefix="/user")
@user_routes.post("/signup")
async def signup(body:schemas.userschema,bg_task:BackgroundTasks,db:Session=Depends(get_db)):
    return await controller.singup(body,bg_task,db)

@user_routes.post("/verify_email")
def email_verify(body:schemas.email_verificationschema,body2=schemas.userschema,db:Session=Depends(get_db)):
    return controller.email_verify(body,body2,db)
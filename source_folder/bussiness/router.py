from source_folder.utils.db import get_db
from sqlalchemy.orm import Session
from source_folder.bussiness import schemas,controller
from source_folder.users.model import Verified_users
from source_folder.users.controller import authenticate
from fastapi import APIRouter,Request,Form,Depends,UploadFile,File
main_route=APIRouter()
from fastapi.templating import Jinja2Templates
template=Jinja2Templates(directory="template")
@main_route.get("/main")
def main_page(request:Request,user:Verified_users=Depends(authenticate)):
    if user.bussiness==None:
        return template.TemplateResponse(request=request,name="main_page.HTML",context = {"user_name": user.name,"has_business": False,"business_name": None})
    return template.TemplateResponse(request=request,name="main_page.HTML",context = {"user_name": user.name,"has_business": True,"business_name": user.bussiness})
    
@main_route.get("/business/add_business")
def business(request:Request):
    return template.TemplateResponse(request=request,name="main_page.HTML",context={})
@main_route.post("/business/add_business")
def business(request:Request,bussiness_name:str=Form(...),bussiness_profile:UploadFile=File(...),db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    body=schemas.businessschema(bussiness_name=bussiness_name)
    result=controller.add_bussiness(body,db,user,bussiness_profile)
    return template.TemplateResponse(request=request,name="main_page.HTML",context={"result":result})

@main_route.get("/bussiness/edit")
def edit_bussiness(request:Request):
    return template.TemplateResponse(request=request,name="main_page.HTML",context={})
@main_route.put("/bussiness/edit/name")
def edit_bussiness_name(request:Request,new_name:str=Form(...),db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    result=controller.edit_bussiness_name(new_name,db,user)
    return template.TemplateResponse(request=request,name="main_page.HTML",context={"result":result})
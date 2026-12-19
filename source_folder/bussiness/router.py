from source_folder.utils.db import get_db
from sqlalchemy.orm import Session
from source_folder.bussiness import schemas,controller,model
from source_folder.users.model import Verified_users
from source_folder.users.controller import authenticate
from fastapi import APIRouter,Request,Form,Depends,UploadFile,File,status
from fastapi.responses import RedirectResponse
main_route=APIRouter()
from fastapi.templating import Jinja2Templates
template=Jinja2Templates(directory="template")
@main_route.get("/main")
def main_page(request:Request,db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    if user.bussiness==None:
        return template.TemplateResponse(request=request,name="main_page.HTML",context = {"user_name": user.name,"has_business": False,"business_name": None,"bussiness_profile":None})
    bussiness_info=db.query(model.businessesmodel).filter(model.businessesmodel.owner_id==user.id).first()
    return template.TemplateResponse(request=request,name="main_page.HTML",context = {"user_name": user.name,"has_business": True,"business_name": user.bussiness,"business_profile": "/" + bussiness_info.bussiness_profile.replace("\\", "/")})
    
@main_route.get("/business/add")
def business(request:Request,user:Verified_users=Depends(authenticate)):
    return template.TemplateResponse(request=request,name="bussiness.HTML",context={"user_name":user.name})
@main_route.post("/business/add")
def business(request:Request,bussiness_name:str=Form(...),bussiness_profile:UploadFile|None=File(None),db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    body=schemas.businessschema(bussiness_name=bussiness_name)
    controller.add_bussiness(body,db,user,bussiness_profile)
    return RedirectResponse(url="/main",status_code=status.HTTP_303_SEE_OTHER)

@main_route.get("/bussiness/edit/name")
def edit_bussiness_name(request:Request):
    return template.TemplateResponse(request=request,name="main_page.HTML",context={})
@main_route.post("/bussiness/edit/name")
def edit_bussiness_name(request:Request,new_name:str=Form(...),db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    result=controller.edit_bussiness_name(new_name,db,user)
    return template.TemplateResponse(request=request,name="main_page.HTML",context={"result":result})
@main_route.get("/bussiness/edit/profile")
def edit_bussiness_profile(request:Request):
    return template.TemplateResponse(request=request)
@main_route.post("/bussiness/edit/profile")
def edit_bussiness_profile(request:Request,new_profile:UploadFile=File(...),db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    result=controller.edit_bussiness_profile(new_profile,db,user)
    return template.TemplateResponse(request=request,name="main_page.HTML",context={"result":result})

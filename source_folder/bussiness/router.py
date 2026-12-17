from source_folder.utils.db import get_db
from sqlalchemy.orm import Session
from source_folder.bussiness import schemas,controller
from fastapi import APIRouter,Request,Form,Depends
main_route=APIRouter(prefix="/main")
from fastapi.templating import Jinja2Templates
template=Jinja2Templates(directory="template")
@main_route.get("/business/add_business")
def business(request:Request):
    return template.TemplateResponse(request=request,name="main_page.HTML",context={})
@main_route.post("/business/add_business")
def business(request:Request,bussiness_name:str=Form(...),db:Session=Depends(get_db)):
    body=schemas.businessschema(bussiness_name=bussiness_name)
    result=controller.add_bussiness(body,db)
    return template.TemplateResponse(request=request,name="main_page.HTML",context={"result":result})
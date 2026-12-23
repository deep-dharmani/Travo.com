from sqlalchemy.orm import Session
from fastapi import Request,Depends,Form,File,UploadFile,status,APIRouter,HTTPException
from fastapi.responses import RedirectResponse,Response
from source_folder.utils.db import get_db
from source_folder.users  import model,controller
from source_folder.vehicle.schemas import vehicleschema,edit_availability_schema
from source_folder.vehicle.controller import add_vehicle,all_vehicles
from fastapi.templating import Jinja2Templates
from source_folder.vehicle.model import vehicles
from source_folder.bussiness.model import businessesmodel
vehicle_route=APIRouter()
template=Jinja2Templates(directory="template")
@vehicle_route.get("/add_vehicle")
def add_vehicle_(request:Request,user:model.Verified_users=Depends(controller.authenticate)):
    return template.TemplateResponse(request=request,name="vehicles.html",context={"user_id":user.id})
@vehicle_route.post("/add_vehicle")
def add_vehicle_(request:Request,vehicle_name:str=Form(...),plate_no:str=Form(...),
vehicle_pic:UploadFile=File(...),Transport_type:str=Form(...),Phone_number:str=Form(...),db:Session=Depends(get_db)
,user:model.Verified_users=Depends(controller.authenticate)):
    body=vehicleschema(vehicle_name=vehicle_name,plate_no=plate_no,Transport_type=Transport_type,Phone_number=Phone_number)
    all_vehicles:vehicles=db.query(vehicles).filter(vehicles.plate_no==body.plate_no).first()
    if all_vehicles:
        bussiness_name=db.query(businessesmodel).filter(businessesmodel.id==all_vehicles.bussiness_id).first()
        raise HTTPException(400,f"We allready have vehicle with no: {body.plate_no} for {bussiness_name.bussiness_name} for more information contact us")
    add_vehicle(body,vehicle_pic,db,user)
    return RedirectResponse(url="/all_vehicles",status_code=status.HTTP_303_SEE_OTHER)
@vehicle_route.get("/all_vehicles")
def all_vehicles_(request:Request,db:Session=Depends(get_db),user:model.Verified_users=Depends(controller.authenticate)):
    result= all_vehicles(db,user)
    for vehcile in result:
        print(vehcile.plate_no,vehcile.Available,type(vehcile.Available))
    return template.TemplateResponse(request=request,name="all_vehicles.html",context={"vehicles":result,"user":user})

@vehicle_route.post("/edit_availability")
def edit_availability(request:Request,db:Session=Depends(get_db),new_availability:bool=Form(...),vehical_plate_no:str=Form(...),user:model.Verified_users=Depends(controller.authenticate)):
    body=edit_availability_schema(new_availability=new_availability,vehical_plate_no=vehical_plate_no)
    bussiness=db.query(businessesmodel).filter(businessesmodel.owner_id==user.id).first()
    if not bussiness:
        raise HTTPException(400,"Having no any bussiness")
    vehicle=db.query(vehicles).filter(vehicles.bussiness_id==bussiness.id,vehicles.plate_no==body.vehical_plate_no).first()
    if not vehicle:
        raise HTTPException(404,"vehicle Not found")
    vehicle.Available=new_availability
    db.commit()
    db.refresh(vehicle)
    return Response(status_code=204)
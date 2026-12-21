from source_folder.users.model import Verified_users
from source_folder.users.controller import authenticate 
from fastapi import Request,Depends,APIRouter,Form,status,HTTPException
from source_folder.vehicle.model import vehicles
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from source_folder.Routes import controller
from source_folder.utils.db import get_db
from fastapi.templating import Jinja2Templates
from source_folder.Routes.schemas import routeschema,privaterouteschema
from source_folder.Routes.model import routesmodel
template=Jinja2Templates(directory="template")
add_route_=APIRouter()
@add_route_.get("/add_route")
def add_route(request:Request,vehicle_id:int,user:Verified_users=Depends(authenticate),db:Session=Depends(get_db)):
    vehicle:vehicles=db.query(vehicles).filter(vehicles.id==vehicle_id).first()
    if not vehicle:
        raise HTTPException(400,"vehicle not found")
    return template.TemplateResponse(request=request,name="Routes.html",\
context={"user_id":user.id,"vehicle_id": vehicle_id,"transport_type": vehicle.Transport_type})
@add_route_.post("/add_route")
def add_route(From:str=Form(...),from_longitude:float=Form(...),from_latitude:float=Form(...)\
,Towards:str=Form(...),toward_longitude:float=Form(...),toward_latitude:float=Form(...),vehicle_id:int=Form(...)\
,db:Session=Depends(get_db),user:Verified_users=Depends(authenticate)):
    body=routeschema(From=From,from_longitude=from_longitude,from_latitude=from_latitude,Towards=Towards,\
toward_longitude=toward_longitude,toward_latitude=toward_latitude,vehicle_id=vehicle_id)
    controller.add_route(db,body,user)
    return RedirectResponse(url=f"/all_routes?vehicle_id={vehicle_id}",status_code=status.HTTP_303_SEE_OTHER)
@add_route_.post("/add_private_route")
def add_private(From:str=Form(...),Towards:str=Form(...),vehicle_id:int=Form(...),db:Session=Depends(get_db),\
user:Verified_users=Depends(authenticate)):
    body=privaterouteschema(From=From,Towards=Towards,vehicle_id=vehicle_id)
    controller.add_private_route(db,body,user)
    return RedirectResponse(url=f"/all_routes?vehicle_id={vehicle_id}",status_code=status.HTTP_303_SEE_OTHER)
@add_route_.get("/all_routes")
def all_route(request:Request,vehicle_id:int,user:Verified_users=Depends(authenticate),db:Session=Depends(get_db)):
    routes=db.query(routesmodel).filter(routesmodel.vehicle_id==vehicle_id).all()
    return template.TemplateResponse(request=request,name="all_routes.html",context={"routes":routes,"user":user.id,\
"vehicle_id": vehicle_id})

@add_route_.get("/search_route")
def search_route(request:Request,user:Verified_users=Depends(authenticate)):
    return template.TemplateResponse(request=request,name="main_page.HTML",context={"user":user.id})
@add_route_.post("/search_route")
def search_route(request:Request,From:str=Form(...),Towards:str=Form(...),db:Session=Depends(get_db)\
,user:Verified_users=Depends(authenticate)):
    starting_city=From.strip().lower()
    ending_destination=Towards.strip().lower()
    private_vehicles:vehicles=db.query(vehicles).join(routesmodel,vehicles.id==routesmodel.vehicle_id)\
.filter(routesmodel.From==starting_city,routesmodel.Towards==ending_destination,vehicles.Transport_type=="private Travellers",\
routesmodel.from_latitude.isnot(None),routesmodel.from_longitude.isnot(None),routesmodel.toward_latitude.isnot(None),routesmodel\
.toward_longitude.isnot(None),vehicles.Available=="true").all()
    public_vehicles:vehicles=db.query(vehicles).join(routesmodel,vehicles.id==routesmodel.vehicle_id)\
    .filter(routesmodel.From==starting_city,routesmodel.Towards==ending_destination,vehicles.Transport_type=="Public",\
    routesmodel.from_latitude.isnot(None),routesmodel.from_longitude.isnot(None),routesmodel.toward_latitude.isnot(None),routesmodel\
    .toward_longitude.isnot(None),vehicles.Available=="true").all()
    return template.TemplateResponse(request=request,name="find_routes.HTML",context={"user":user.id,\
"private_vehicals":private_vehicles,"public_vehicals":public_vehicles,"From":From,"Towards":Towards})
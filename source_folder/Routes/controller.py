from sqlalchemy.orm import Session
from source_folder.Routes import schemas
from fastapi import HTTPException
from source_folder.bussiness.model import businessesmodel
from source_folder.Routes.model import routesmodel
from source_folder.users.model import Verified_users
from source_folder.vehicle.model import vehicles
def add_route(db:Session,body:schemas.routeschema,user:Verified_users):
    bussiness=db.query(businessesmodel).filter(businessesmodel.owner_id==user.id).first()
    if not bussiness:
        raise HTTPException(400,"This user has no any bussiness")
    vehicle=db.query(vehicles).filter(vehicles.bussiness_id==bussiness.id,vehicles.id==body.vehicle_id).first()
    if not vehicle:
        raise HTTPException(400,"vehicle not found")
    final_model=routesmodel(From=body.From.strip().lower(),from_longitude=body.from_longitude,\
from_latitude=body.from_latitude,Towards=body.Towards.strip().lower(),toward_longitude=body.\
toward_longitude,toward_latitude=body.toward_latitude,vehicle_id=body.vehicle_id)
    db.add(final_model)
    db.commit()
def add_private_route(db:Session,body:schemas.privaterouteschema,user:Verified_users):
    bussiness=db.query(businessesmodel).filter(businessesmodel.owner_id==user.id).first()
    if not bussiness:
        raise HTTPException(400,"This user has no any bussiness")
    vehicle=db.query(vehicles).filter(vehicles.bussiness_id==bussiness.id,vehicles.id==body.vehicle_id).first()
    if not vehicle:
        raise HTTPException(400,"vehicle not found")
    final_model=routesmodel(From=body.From.strip().lower(),from_longitude=None,\
    from_latitude=None,Towards=body.Towards.strip().lower(),toward_longitude=None,toward_latitude=None,vehicle_id=body.vehicle_id)
    db.add(final_model)
    db.commit()
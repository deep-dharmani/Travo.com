from source_folder.vehicle.schemas import vehicleschema
from source_folder.users.model import Verified_users
from source_folder.bussiness.model import businessesmodel
from source_folder.vehicle.model import vehicles
from sqlalchemy.orm import Session
from pathlib import Path
import shutil
from fastapi import UploadFile,HTTPException
def add_vehicle(body:vehicleschema,vehicle_pic:UploadFile,db:Session,user:Verified_users):
    bussiness_info=db.query(businessesmodel).filter(businessesmodel.owner_id==user.id).first()
    if not bussiness_info:
        raise HTTPException(400,"User have no any business")
    if vehicle_pic and vehicle_pic.filename:
        upload_folder = Path("uploads/vehicle")
        upload_folder.mkdir(parents=True, exist_ok=True)
        extension = Path(vehicle_pic.filename).suffix.lower()
        if extension not in [".jpg", ".jpeg", ".png", ".webp"]:
            raise HTTPException(400, "Invalid image format.")
        import uuid
        file_path = upload_folder / f"{uuid.uuid4().hex}{extension}"
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(vehicle_pic.file, buffer)
        profile_path = f"/uploads/vehicle/{file_path.name}"
    else:
        profile_path = "/static/images/default_business.svg"
    vehicle=vehicles(plate_no=body.plate_no,vehicle_name=body.vehicle_name,vehicle_pic=profile_path,Phone_number=body.Phone_number,Available=False,Transport_type=body.Transport_type,bussiness_id=bussiness_info.id)
    db.add(vehicle)
    db.commit()
    return {"vehicle added succesfully"}

def all_vehicles(db:Session,user:Verified_users):
    business=db.query(businessesmodel).filter(businessesmodel.owner_id==user.id).first()
    if not business:
        raise HTTPException(400,"Having no any bussiness")
    vehicles_info=db.query(vehicles).filter(vehicles.bussiness_id==business.id).all()
    return vehicles_info
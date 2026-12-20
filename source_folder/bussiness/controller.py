from source_folder.bussiness import schemas,model
from sqlalchemy.orm import Session
from source_folder.users.model import usermodel,Verified_users
from fastapi import UploadFile,HTTPException
from pathlib import Path
import shutil
import uuid
def add_bussiness(body:schemas.businessschema,db:Session,user:usermodel,bussiness_profile:UploadFile|None=None):
    allready_bussiness=db.query(model.businessesmodel).filter(model.businessesmodel.owner_id==user.id).first()
    if allready_bussiness:
        raise HTTPException(400,"Someone allready created a bussiness using this profile")
    is_bussiness_name_exisist=db.query(model.businessesmodel).filter(model.businessesmodel.bussiness_name==body.bussiness_name).first()
    if is_bussiness_name_exisist:
        raise HTTPException(400,"Please add another name this name allready exisist")
    data=body.model_dump()
    if bussiness_profile and bussiness_profile.filename:
        upload_folder = Path("uploads/logo")
        upload_folder.mkdir(parents=True, exist_ok=True)
        extension = Path(bussiness_profile.filename).suffix.lower()
        if extension not in [".jpg", ".jpeg", ".png", ".webp"]:
            raise HTTPException(400, "Invalid image format.")
        import uuid
        file_path = upload_folder / f"{uuid.uuid4().hex}{extension}"
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(bussiness_profile.file, buffer)
        profile_path = f"/uploads/logo/{file_path.name}"
    else:
        profile_path = "/static/images/default_business.svg"
    user_info:Verified_users=db.query(Verified_users).filter(Verified_users.id==user.id).first()
    business=model.businessesmodel(bussiness_name=data["bussiness_name"],\
bussiness_profile=str(profile_path),owner_id=user.id)
    user_info.bussiness=data["bussiness_name"]
    db.add(business)
    db.commit()
    db.refresh(business)
    db.refresh(user_info)
    return "Bussiness created succesfully"

def edit_bussiness_name(new_name:str,db:Session,user:usermodel):
    is_bussiness_name_exisist=db.query(model.businessesmodel).filter(model.businessesmodel.bussiness_name==new_name).first()
    if is_bussiness_name_exisist:
        raise HTTPException(400,"This name allready exisist")
    bussiness:model.businessesmodel=db.query(model.businessesmodel).filter(model.businessesmodel.owner_id==user.id).first()
    bussiness.bussiness_name=new_name
    user_info:Verified_users=db.query(Verified_users).filter(Verified_users.id==user.id).first()
    user_info.bussiness=new_name
    db.commit()
    db.refresh(bussiness)
    db.refresh(user_info)
    return {"result":" user changed successfully"}


def edit_bussiness_profile(new_profile: UploadFile,db: Session,user: usermodel):
    bussiness = (db.query(model.businessesmodel).filter( model.businessesmodel.owner_id == user.id
        ).first())
    if not bussiness:
       raise HTTPException(404, "Business not found.")
    if not new_profile or not new_profile.filename:
        raise HTTPException(400, "Please select an image.")
    extension = Path(new_profile.filename).suffix.lower()
    if extension not in [".jpg", ".jpeg", ".png", ".webp"]:
        raise HTTPException(400, "Invalid image format.")
    upload_folder = Path("uploads/logo")
    upload_folder.mkdir(parents=True, exist_ok=True)
    file_path = upload_folder / f"{uuid.uuid4().hex}{extension}"
    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(new_profile.file, buffer)
        bussiness.bussiness_profile = f"/uploads/logo/{file_path.name}"
        db.commit()
        db.refresh(bussiness)
    except Exception:
        db.rollback()
        file_path.unlink(missing_ok=True)
        raise
    finally:
        new_profile.file.close()
    return {"result": "Business profile updated successfully"}

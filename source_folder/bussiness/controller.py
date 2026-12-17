from source_folder.bussiness import schemas,model
from sqlalchemy.orm import Session



def add_bussiness(body:schemas.businessschema,db:Session):
    data=body.model_dump()
    business=model.businessesmodel(bussiness_name=data["bussiness_name"])
    db.add(business)
    db.commit()
    return "bussiness created succesfully"
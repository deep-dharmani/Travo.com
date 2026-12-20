from pydantic import BaseModel

class vehicleschema(BaseModel):
    vehicle_name:str
    plate_no:str
    Transport_type:str
    Phone_number:int

class edit_availability_schema(BaseModel):
    new_availability:bool
    vehical_plate_no:str
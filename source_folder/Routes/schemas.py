from pydantic import BaseModel

class routeschema(BaseModel):
    From:str
    from_longitude:float
    from_latitude:float
    Towards:str
    toward_longitude:float
    toward_latitude:float
    vehicle_id:int

class privaterouteschema(BaseModel):
    From:str
    Towards:str
    vehicle_id:int
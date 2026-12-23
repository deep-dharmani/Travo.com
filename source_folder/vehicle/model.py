from source_folder.utils.db import base
from sqlalchemy import Column,String,BigInteger,ForeignKey,Boolean,Integer
class vehicles(base):
    __tablename__="vehicles"
    id=Column(Integer,primary_key=True,nullable=False)
    plate_no=Column(String,nullable=False)
    vehicle_name=Column(String,nullable=False)
    vehicle_pic=Column(String,nullable=False)
    Transport_type=Column(String,nullable=False)
    Phone_number=Column(String,nullable=False)
    Available=Column(Boolean,default=False,nullable=False)
    bussiness_id=Column(Integer,ForeignKey("bussinesses.id",ondelete="CASCADE"),nullable=False)
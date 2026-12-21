from source_folder.utils.db import base
from sqlalchemy import String,ForeignKey,Column,Integer,Float
class routesmodel(base):
    __tablename__="routes"
    id=Column(Integer,primary_key=True)
    From=Column(String,nullable=False)
    from_longitude=Column(Float,nullable=False)
    from_latitude=Column(Float,nullable=False)
    Towards=Column(String,nullable=False)
    toward_longitude=Column(Float,nullable=False)
    toward_latitude=Column(Float,nullable=False)
    vehicle_id=Column(Integer,ForeignKey("vehicles.id",ondelete="CASCADE"),nullable=False)
from source_folder.utils.db import base
from sqlalchemy import Column,String,Integer,ForeignKey,DateTime,func

class  businessesmodel(base):
    __tablename__="bussinesses"
    id=Column(Integer,primary_key=True)
    bussiness_name=Column(String,nullable=False)
    bussiness_profile=Column(String,nullable=False)
    owner_id=Column(Integer,ForeignKey("All_verified_users.id",ondelete="CASCADE"),unique=True,nullable=False)
    created=Column(DateTime(timezone=True),server_default=func.now())

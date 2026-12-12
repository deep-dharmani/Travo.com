from fastapi import FastAPI
from source_folder.utils.db import base,engine
from source_folder.users.router import user_routes
app=FastAPI(title="Travo",description="Safe travel with safe service")
base.metadata.create_all(engine)
app.include_router(user_routes)
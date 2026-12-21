from fastapi import FastAPI
from source_folder.utils.db import base,engine
from source_folder.users.router import user_routes
from source_folder.vehicle.router import vehicle_route
from source_folder.Routes.router import add_route_
from source_folder.bussiness.router import main_route
from fastapi.staticfiles import StaticFiles
app=FastAPI(title="Travo",description="Safe travel with safe service")
base.metadata.create_all(engine)
app.include_router(user_routes)
app.include_router(main_route)
app.include_router(vehicle_route)
app.include_router(add_route_)
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/uploads",StaticFiles(directory="uploads"),name="uploads")
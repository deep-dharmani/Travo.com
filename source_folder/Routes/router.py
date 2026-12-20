from source_folder.bussiness.router import main_route
from fastapi import route
@main_route.get("/add_route")
def add_route(request)
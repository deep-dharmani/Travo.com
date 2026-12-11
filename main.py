import uvicorn
from fastapi import FastAPI
from source_folder.utils.db import base,engine

app=FastAPI(title="Travo",description="Safe travel with safe service")
base.metadata.create_all(engine)

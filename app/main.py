from fastapi import FastAPI

from app.Routes import yt
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()



app.include_router(yt.router)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api import files, alerts

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(files.router, prefix="/files", tags=["files"])
app.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import drafts, health

app = FastAPI(title="Clinical Agent")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")],
    allow_methods=["GET", "POST", "PATCH", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(health.router)
app.include_router(drafts.router)
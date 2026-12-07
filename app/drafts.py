from pydantic import BaseModel
from fastapi import APIRouter
router = APIRouter()

class DraftRequest(BaseModel):
    encounter_notes: str

class DraftOut(BaseModel):
    summary: str = None
    sections: list[str] = []
    warnings: list[str] = []
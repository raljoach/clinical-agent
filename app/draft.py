from fastapi import APIRouter
from typing import Annotated
from pydantic import BaseModel, StringConstraints

NonEmptyStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

class DraftRequest(BaseModel):
    encounter_notes: NonEmptyStr

class DraftOut(BaseModel):
    summary: str = None
    sections: list[str] = []
    warnings: list[str] = []

router = APIRouter()
@router.post("/draft", response_model=DraftOut)
async def add_draft(request: DraftRequest):
    return DraftOut()
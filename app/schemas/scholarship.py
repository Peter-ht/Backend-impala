from typing import  Literal
from pydantic import BaseModel, ConfigDict, Field


Status = Literal["nominated", "approved", "declined"]

class ScholarshipCreate(BaseModel):
    member_id: int
    club: str = Field(min_length=1, max_length=100)
    status: Status = "nominated"
    notes: str = Field(default="", max_length=300)


class ScholarshipUpdate(BaseModel):
    club: str | None = Field(default=None, min_length=1, max_length=100)
    status: Status | None = None
    notes: str | None = Field(default=None, max_length=300)

class ScholarshipOut(ScholarshipCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    member_name: str

class CandidateOut(BaseModel):
    member_id: int
    name: str
    played: int
    wins: int
    win_rate: float
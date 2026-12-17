from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Status = Literal["upcoming", "ongoing", "finished"]


class TournamentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    starts_on: date
    prize: str = Field(default="", max_length=150)
    status: Status = "upcoming"


class TournamentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    starts_on: date | None = None
    prize: str | None = Field(default=None, max_length=150)
    status: Status | None = None

class TournamentOut(TournamentCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int

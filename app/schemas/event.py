from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    starts_at: datetime
    location: str = Field(default="", max_length=120)
    notes: str = Field(default="", max_length=300)


class EventUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    starts_at: datetime | None = None
    location: str | None = Field(default=None, max_length=120)
    notes: str | None = Field(default=None, max_length=300)


class EventOut(EventCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
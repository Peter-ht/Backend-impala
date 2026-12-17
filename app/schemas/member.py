from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Plan = Literal["monthly", "annual"]


class MemberBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    phone: str = Field(default="", max_length=20)
    email: str = Field(default="", max_length=50)
    plan: Plan = "monthly"

class MemberCreate(MemberBase):
    expires_on: date | None = None

class MemberUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    phone:str | None = Field(default=None, max_length=20)
    email:str | None = Field(default=None, max_length=50)
    plan: Plan | None = None
    expires_on : date | None = None

class MemberOut(MemberBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    expires_on: date
    status: str = "active"

from datetime import date
from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column


from ..database import Base

class Member(Base):
    __tablename___ = "members"


    id:Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    phone: Mapped[str] =mapped_column(String(30), default="")
    email: Mapped[str] = mapped_column(String(120), default="")
    plan: Mapped[str] = mapped_column(String(20), default="monthly")
    expires_on: Mapped[date] = mapped_column(Date)
    
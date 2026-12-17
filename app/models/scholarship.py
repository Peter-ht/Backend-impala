from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .member import Member
from ..database import Base

class Scholarship(Base):
    __tablename__ = "scholarships"


    id: Mapped[int] = mapped_column(primary_key=True)
    member_id: Mapped[int] = mapped_column(ForeignKey("members.id"),unique=True)
    club: Mapped[str] = mapped_column(String(120))
    status: Mapped[str] = mapped_column(String(20), default="nominated")
    notes: Mapped[str] = mapped_column(String(300), default="")

    member: Mapped["Member"] = relationship()

    @property
    def member_name(self):
        return self.member.name
    
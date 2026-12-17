from datetime import date

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base
from .member import Member

class Match(Base):
    __tablename__ = "matches"

    id: Mapped[int] = mapped_column(primary_key=True)
    tournament_id: Mapped[int] = mapped_column(ForeignKey("tournaments.id", ondelete="CASCADE"))
    round: Mapped[str] = mapped_column(String(40), default="")
    player1_id: Mapped[int] = mapped_column(ForeignKey("members.id"))
    player2_id: Mapped[int] = mapped_column(ForeignKey("members.id"))
    score: Mapped[str] = mapped_column(String(60), default="") 
    winner_id: Mapped[int | None] = mapped_column(ForeignKey("members.id"), default=None)
    played_on: Mapped[date | None] = mapped_column(Date, default=None)

    player1: Mapped["Member"] = relationship(foreign_keys=[player1_id])
    player2: Mapped["Member"] = relationship(foreign_keys=[player2_id])

    @property
    def player1_name(self):
        return self.player1.name

    @property
    def player2_name(self):
        return self.player2.name
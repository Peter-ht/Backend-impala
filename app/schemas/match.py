from datetime import date

from pydantic import BaseModel, ConfigDict, Field, model_validator


class MatchCreate(BaseModel):
    tournament_id: int
    round: str = Field(default="", max_length=30)
    player1_id: int
    player2_id: int
    score: str = Field(default="", max_length=60)
    winner_id: int | None = None
    played_on: date | None = None


    @model_validator(mode="after")
    def check_players(self):
        if self.player1_id == self.player2_id:
            raise ValueError("A match needs two different players")
        if self.winner_id is not None and self.winner_id not in (self.player1_id, self.player2_id):
            raise ValueError("The winner must be one of the two players")
        return self


class MatchUpdate(BaseModel):
    round: str | None = Field(default=None, max_length=30)
    score: str | None = Field(default=None, max_length=60)
    winner_id: int | None = None
    played_on: date | None = None


class MatchOut(MatchCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    player1_name: str
    player2_name: str

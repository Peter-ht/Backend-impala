from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import apply_updates, get_db, get_or_404, save
from ..models.match import Match
from ..models.member import Member
from ..models.tournament import Tournament
from ..schemas.match import MatchCreate, MatchOut, MatchUpdate

router = APIRouter(prefix="/api/scores", tags=["scores"])

@router.get("", response_model=list[MatchOut])
def list_matches(tournament_id:int | None = None, db: Session = Depends(get_db)):
    query = select(Match).order_by(Match.played_on.desc())
    if tournament_id is not None:
        query = query.where(Match.tournament_id == tournament_id)
    return db.scalars(query).all()

@router.post("", response_model=MatchOut, status_code=201)
def create_match(data: MatchCreate, db: Session = Depends(get_db)):
    get_or_404(db, Tournament, data.tournament_id)
    get_or_404(db, Member, data.player1_id)
    get_or_404(db, Member, data.player2_id)
    return save(db, Match(**data.model_dump()))

@router.put("/{match_id}", response_model=MatchOut)
def record_score(match_id:int, data: MatchUpdate, db: Session = Depends(get_db)):
    match = apply_updates(get_or_404(db, Match, match_id), data)
    if match.winner_id not in (None, match.player1_id, match.player2_id):
        db.rollback()
        raise HTTPException(422, "The winner must be one of the two players")
    return save(db, match)

@router.delete("/{match_id}", status_code=204)
def delete_match(match_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Match, match_id))
    db.commit()
    

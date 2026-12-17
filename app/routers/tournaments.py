from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import apply_updates, get_db, get_or_404, save
from ..models.tournament import Tournament
from ..schemas.tournament import TournamentCreate, TournamentOut, TournamentUpdate

router = APIRouter(prefix="/api/tournaments", tags=["tournaments"])

@router.get("", response_model=list[TournamentOut])
def list_tournaments(db: Session = Depends(get_db)):
    return db.scalars(select(Tournament).order_by(Tournament.starts_on.desc())).all()

@router.post("", response_model=TournamentOut, status_code=201)
def create_tournament(data: TournamentCreate, db: Session = Depends(get_db)):
    return save(db, Tournament(**data.model_dump()))


@router.put("/{tournament_id}", response_model=TournamentOut)
def update_tournament(tournament_id:int, data: TournamentUpdate, db: Session = Depends(get_db)):
    return save(db, apply_updates(get_or_404(db, Tournament, tournament_id), data))


@router.delete("/{tournament_id}", status_code=204)
def delete_tournament(tournament_id:int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Tournament, tournament_id))
    db.commit()

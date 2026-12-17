from collections import Counter

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..database import apply_updates, get_db, get_or_404, save
from ..models.match import Match
from ..models.member import Member
from ..models.scholarship import Scholarship
from ..schemas.scholarship import CandidateOut, ScholarshipCreate, ScholarshipOut, ScholarshipUpdate

router = APIRouter(prefix="/api/scholarships", tags=["scholarships"])


@router.get("/candidates", response_model=list[CandidateOut])
def candidates(limit: int = 5, db: Session = Depends(get_db)):
    """Draft list: players ranked by match wins, then win rate, from finished matches."""
    played, wins = Counter(), Counter()
    for m in db.scalars(select(Match).where(Match.winner_id.is_not(None))):
        played[m.player1_id] += 1
        played[m.player2_id] += 1
        wins[m.winner_id] += 1
    ranked = sorted(played, key=lambda p: (wins[p], wins[p] / played[p]), reverse=True)[:limit]
    names = {m.id: m.name for m in db.scalars(select(Member).where(Member.id.in_(ranked)))}
    return [
        CandidateOut(member_id=p, name=names[p], played=played[p], wins=wins[p],
                     win_rate=round(wins[p] / played[p], 2))
        for p in ranked
    ]


@router.get("", response_model=list[ScholarshipOut])
def list_scholarships(db: Session = Depends(get_db)):
    return db.scalars(select(Scholarship).order_by(Scholarship.id.desc())).all()


@router.post("", response_model=ScholarshipOut, status_code=201)
def nominate(data: ScholarshipCreate, db: Session = Depends(get_db)):
    get_or_404(db, Member, data.member_id)
    try:
        return save(db, Scholarship(**data.model_dump()))
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "This member already has a scholarship record.")


@router.put("/{scholarship_id}", response_model=ScholarshipOut)
def update_scholarship(scholarship_id: int, data: ScholarshipUpdate, db: Session = Depends(get_db)):
    return save(db, apply_updates(get_or_404(db, Scholarship, scholarship_id), data))


@router.delete("/{scholarship_id}", status_code=204)
def delete_scholarship(scholarship_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Scholarship, scholarship_id))
    db.commit()
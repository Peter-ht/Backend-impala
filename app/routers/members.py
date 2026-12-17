from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.match import Match
from ..models.member import Member
from ..models.scholarship import Scholarship
from ..schemas.member import MemberCreate, MemberOut, MemberUpdate
from ..services.inactivity import INACTIVE_AFTER_DAYS, status_of
from ..services.renewals import PLAN_DAYS, renew

router = APIRouter(prefix="/api/members", tags=["members"])


def to_out(member:Member) -> MemberOut:
    out = MemberOut.model_validate(member)
    out.status = status_of(member)
    return out

def get_or_404(db: Session, member_id:int) -> Member:
    member = db.get(Member, member_id)
    if not member:
        raise HTTPException(404, "Member not found")
    return member

@router.get("", response_model=list[MemberOut])
def list_members(db: Session = Depends(get_db)):
    return [to_out(m) for m in db.scalars(select(Member).order_by(Member.name))]

@router.post("", response_model=MemberOut, status_code=201)
def create_member(data: MemberCreate, db: Session = Depends(get_db)):
    fields= data.model_dump()
    fields["expires_on"] = data.expires_on or date.today() + timedelta(days=PLAN_DAYS[data.plan])
    member = Member(**fields)
    db.add(member)
    db.commit()
    db.refresh(member)
    return to_out(member)


@router.post("/remove-inactive")
def remove_inactive(db:Session = Depends(get_db)):
    cutoff = date.today() - timedelta(days=INACTIVE_AFTER_DAYS)

    result = db.execute(
        delete(Member).where(
            Member.expires_on < cutoff,
            Member.id.not_in(select(Match.player1_id)),
            Member.id.not_in(select(Match.player2_id)),
            Member.id.not_in(select(Scholarship.member_id)),

        )
    )
    db.commit()
    return {"removed" : result.rowcount}

@router.put("/{member_id}", response_model=MemberOut)
def update_member(member_id:int, data: MemberUpdate, db: Session = Depends(get_db)):
    member = get_or_404(db, member_id)
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(member, key, value)
    db.commit()
    db.refresh(member)
    return to_out(member)


@router.post("/{member_id}/renew", response_model=MemberOut)
def renew_member(member_id:int, db: Session = Depends(get_db)):
    member = get_or_404(db, member_id)
    renew(member)
    db.commit()
    db.refresh(member)
    return to_out(member)


@router.delete("/{member_id}", status_code=204)
def delete_member(member_id:int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, member_id))
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(409, "This member has match or scholarship records and can't be removed")

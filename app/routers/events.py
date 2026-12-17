from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import apply_updates, get_db, get_or_404, save
from ..models.event import Event
from ..schemas.event import EventCreate, EventOut, EventUpdate

router = APIRouter(prefix="/api/events", tags=["events"])


@router.get("", response_model=list[EventOut])
def list_events(upcoming: bool = False, db: Session = Depends(get_db)):
    query = select(Event).order_by(Event.starts_at)
    if upcoming:
        query = query.where(Event.starts_at >= datetime.now())
    return db.scalars(query).all()


@router.post("", response_model=EventOut, status_code=201)
def create_event(data: EventCreate, db: Session = Depends(get_db)):
    return save(db, Event(**data.model_dump()))


@router.put("/{event_id}", response_model=EventOut)
def update_event(event_id: int, data: EventUpdate, db: Session = Depends(get_db)):
    return save(db, apply_updates(get_or_404(db, Event, event_id), data))


@router.delete("/{event_id}", status_code=204)
def delete_event(event_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, Event, event_id))
    db.commit()
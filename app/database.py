from fastapi import HTTPException
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from .config import DATABASE_URL

is_sqlite = DATABASE_URL.startswith("sqlite")
connect_args = {"check_same_thread": False} if is_sqlite else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autoflush=False, bind=engine)
if is_sqlite:

    @event.listens_for (engine, "connect")
    def enable_foriegn_keys(dbapi_conn, _):
        dbapi_conn.execute("PRAGMA foreign_keys=ON")

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_or_404(db, model, obj_id):
    obj = db.get(model, obj_id)
    if obj is None:
        raise HTTPException(404, f"{model.__name__} not found")
    return obj

def apply_updates(obj, data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(obj,key,value)
    return obj

def save(db, obj):
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj
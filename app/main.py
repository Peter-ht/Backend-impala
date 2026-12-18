from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from  app.config import FRONTEND_URL
from .database import Base, engine
from .models import event, match, member, scholarship, tournament  
from .routers import events, members, scholarships, scores, tournaments



Base.metadata.create_all(engine)

app = FastAPI(title="Impala Casavera Badminton Club API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
)

for r in (members, tournaments, scores, events, scholarships):
     app.include_router(r.router)


@app.get("/")
def health():
     return {"status":"ok"}

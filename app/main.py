from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from .config import FRONTEND_URL
from .database import Base, engine
from .models import event, match, member, scholarship, tournament
from .routers import events, members, scholarships, scores, tournaments

Base.metadata.create_all(engine)

app = FastAPI(title="Impala Casavera Badminton Club API")

print(f"FRONTEND_URL = {FRONTEND_URL!r}")   

@app.middleware("http")
async def log_cors(request: Request, call_next):
    if request.method == "OPTIONS":
        print(f"PREFLIGHT {request.url.path} | browser Origin: {request.headers.get('origin')!r}")
    return await call_next(request)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

for r in (members, tournaments, scores, events, scholarships):
    app.include_router(r.router)


@app.get("/")
def health():
    return {"status": "ok"}
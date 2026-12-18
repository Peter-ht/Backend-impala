import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./club.db")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

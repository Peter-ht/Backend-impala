import os
from importlib import import_module

try:
	load_dotenv = import_module("dotenv").load_dotenv
except ModuleNotFoundError:
	def load_dotenv():
		pass

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./impala.db")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
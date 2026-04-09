import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

BASE_URL = os.getenv("BASE_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 60))

print("ENV PATH:", env_path)
print("BASE_URL FROM ENV:", BASE_URL)
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
MOD_CHAT_ID = int(os.getenv("MOD_CHAT_ID"))
ADMIN_IDS = list(map(int, os.getenv("ADMIN_IDS", "").split(",")))
ANONYMOUS_MODE = os.getenv("ANONYMOUS_MODE", "true").lower() == "true"
DB_PATH = os.getenv("DB_PATH", "complaints.db")
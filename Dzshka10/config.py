import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")


def require_token() -> str:
    if not BOT_TOKEN:
        raise RuntimeError("Не знайдено BOT_TOKEN. Створіть .env")
    return BOT_TOKEN
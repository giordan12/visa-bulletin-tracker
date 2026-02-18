import os


TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
CHECK_INTERVAL = int(os.environ.get("CHECK_INTERVAL", "900"))
BULLETIN_URL = os.environ.get(
    "BULLETIN_URL",
    "https://travel.state.gov/content/travel/en/legal/visa-law0/visa-bulletin.html",
)
STATE_FILE = os.environ.get("STATE_FILE", "/app/data/state.json")

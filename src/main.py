import logging
import time

from src.config import CHECK_INTERVAL, STATE_FILE, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from src.notifier import send_telegram
from src.scraper import get_latest_bulletin
from src.state import load_state, save_state

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def check_bulletin() -> None:
    bulletin = get_latest_bulletin()
    title = bulletin["title"]
    url = bulletin["url"]

    last_seen = load_state(STATE_FILE)

    if last_seen is None:
        logger.info("First run — saving current bulletin without notifying: %s", title)
        save_state(STATE_FILE, title)
        return

    if title != last_seen:
        logger.info("New bulletin detected: %s (was: %s)", title, last_seen)
        message = f"\U0001f195 New Visa Bulletin posted!\n\n{title}\n\n{url}"
        send_telegram(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, message)
        save_state(STATE_FILE, title)
    else:
        logger.info("No change — latest bulletin is still: %s", title)


def main() -> None:
    logger.info("Visa Bulletin Tracker started (interval: %ds)", CHECK_INTERVAL)
    while True:
        try:
            check_bulletin()
        except Exception:
            logger.exception("Error during bulletin check")
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()

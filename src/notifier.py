import logging

import requests

logger = logging.getLogger(__name__)

TIMEOUT = 15


def send_telegram(token: str, chat_id: str, message: str) -> None:
    """Send a message via the Telegram Bot API."""
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}
    resp = requests.post(url, json=payload, timeout=TIMEOUT)
    resp.raise_for_status()
    logger.info("Telegram message sent successfully")

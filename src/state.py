import json
import logging
import os

logger = logging.getLogger(__name__)


def load_state(path: str) -> str | None:
    """Read the last seen bulletin title from the state file."""
    if not os.path.exists(path):
        logger.info("No state file found at %s (first run?)", path)
        return None
    with open(path) as f:
        data = json.load(f)
    return data.get("title")


def save_state(path: str, title: str) -> None:
    """Write the current bulletin title to the state file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump({"title": title}, f)
    logger.info("State saved: %s", title)

import logging
import re

import requests
from bs4 import BeautifulSoup

from src.config import BULLETIN_URL

logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "VisaBulletinTracker/1.0 (+https://github.com/visa-bulletin-tracker)"
}
TIMEOUT = 30


def get_latest_bulletin() -> dict:
    """Fetch the visa bulletin page and return the most recent bulletin title and URL."""
    logger.info("Fetching visa bulletin page: %s", BULLETIN_URL)
    resp = requests.get(BULLETIN_URL, headers=HEADERS, timeout=TIMEOUT)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    # The bulletin links follow the pattern "Visa Bulletin For <Month> <Year>"
    pattern = re.compile(r"Visa Bulletin\s+For\s+\w+\s+\d{4}", re.IGNORECASE)

    for link in soup.find_all("a", string=pattern):
        title = link.get_text(strip=True)
        href = link.get("href", "")
        if href and not href.startswith("http"):
            href = "https://travel.state.gov" + href
        logger.info("Found latest bulletin: %s", title)
        return {"title": title, "url": href}

    raise ValueError("Could not find any visa bulletin link on the page")

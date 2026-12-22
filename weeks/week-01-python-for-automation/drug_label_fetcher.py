
"""Drug-label fetcher (Week 1 project). Day 5: retries, clean errors and logging."""
import logging
import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

load_dotenv()
BASE_URL = os.getenv("OPENFDA_BASE_URL", "https://api.fda.gov/drug/label.json")
API_KEY = os.getenv("OPENFDA_API_KEY", "")

# ---- Logging: every step goes to the screen AND to logs/fetcher.log
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("logs/fetcher.log", encoding="utf-8"), logging.StreamHandler()],
)
log = logging.getLogger("fetcher")
logging.getLogger("urllib3").setLevel(logging.ERROR)   # urllib3's own messages can contain the URL with our key


def make_session():
    """A session that retries 3 times on rate limits and server errors, waiting longer each time."""
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504],
                  allowed_methods=["GET"])
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


def fetch_label(drug):
    """Return the first label for a brand name, or None if openFDA has none."""
    params = {"search": f'openfda.brand_name:"{drug}"', "limit": 1}
    if API_KEY:
        params = {"api_key": API_KEY, **params}
    log.info("Requesting label for %r", drug)
    try:
        response = make_session().get(BASE_URL, params=params, timeout=10)
    except requests.RequestException as exc:
        # Only the error TYPE: the full message would contain the URL with the API key (Day 4 lesson)
        log.error("Network problem after retries: %s", type(exc).__name__)
        raise SystemExit(2)
    if response.status_code == 404:          # permanent: no such drug, don't retry
        log.warning("No label found for %r", drug)
        return None
    if response.status_code != 200:
        log.error("openFDA error %s", response.status_code)
        raise SystemExit(2)
    log.info("Label found for %r", drug)
    return response.json()["results"][0]


if __name__ == "__main__":
    for drug in ["tylenol", "notadrug123"]:
        label = fetch_label(drug)
        if label:
            names = label.get("openfda", {}).get("brand_name", ["?"])
            print("  Brand:", ", ".join(names))

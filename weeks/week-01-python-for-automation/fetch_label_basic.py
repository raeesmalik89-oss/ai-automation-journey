"""Day 4: fetch one drug label from openFDA, with settings read from .env."""
import os

import requests
from dotenv import load_dotenv

load_dotenv()  # copies the lines of .env into environment variables

URL = os.getenv("OPENFDA_BASE_URL", "https://api.fda.gov/drug/label.json")
API_KEY = os.getenv("OPENFDA_API_KEY", "")   # empty = no key, still works


def fetch_label(brand: str) -> dict:
    params = {"search": f'openfda.brand_name:"{brand}"', "limit": 1}
    if API_KEY:
        params = {"api_key": API_KEY, **params}
    response = requests.get(URL, params=params, timeout=10)
    print("Status code:", response.status_code)
    print("Using API key:", "yes" if API_KEY else "no")
    if response.status_code != 200:
        raise SystemExit(f"openFDA error {response.status_code} (URL hidden to protect the API key)")
    return response.json()["results"][0]


if __name__ == "__main__":
    brand = "tylenol"
    label = fetch_label(brand)
    names = label.get("openfda", {}).get("brand_name", ["?"])
    print("\nBrand:", ", ".join(names))
    warnings = label.get("warnings", ["(no warnings section)"])
    print("\nWARNINGS:\n", warnings[0][:800], "...")
    print("\nSource: openFDA. Not for medical decisions.")

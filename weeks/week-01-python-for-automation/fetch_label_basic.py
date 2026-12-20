"""Day 3: fetch one drug label from openFDA and print its warnings."""
import requests

URL = "https://api.fda.gov/drug/label.json"


def fetch_label(brand: str) -> dict:
    params = {"search": f'openfda.brand_name:"{brand}"', "limit": 1}
    response = requests.get(URL, params=params, timeout=10)
    print("Status code:", response.status_code)
    print("Final URL:", response.url)
    response.raise_for_status()          # stops with an error on 4xx / 5xx
    return response.json()["results"][0]


if __name__ == "__main__":
    brand = "tylenol"
    label = fetch_label(brand)
    names = label.get("openfda", {}).get("brand_name", ["?"])
    print("\nBrand:", ", ".join(names))
    warnings = label.get("warnings", ["(no warnings section)"])
    print("\nWARNINGS:\n", warnings[0][:800], "...")
    print("\nSource: openFDA. Not for medical decisions.")

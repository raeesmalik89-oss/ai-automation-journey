"""Day 2: convert a medicine price list CSV into clean JSON."""
import csv
import json
from pathlib import Path

SRC = Path("data/medicine_prices.csv")
DST = Path("data/medicine_prices.json")


def clean_row(row):
    """Strip spaces, convert numbers, return None for empty rows."""
    row = {key.strip(): (value or "").strip() for key, value in row.items()}
    if not row["name"]:
        return None  # skip blank lines
    price = row["price_pkr"]
    return {
        "name": row["name"],
        "strength": row["strength"],
        "pack_size": int(row["pack_size"]),
        "price_pkr": float(price) if price else None,  # missing price stays empty, not 0
    }


def main():
    with SRC.open(newline="", encoding="utf-8") as f:
        rows = [r for r in (clean_row(row) for row in csv.DictReader(f)) if r]
    DST.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    missing = sum(1 for r in rows if r["price_pkr"] is None)
    print(f"Wrote {len(rows)} medicines to {DST} ({missing} without a price)")


if __name__ == "__main__":
    main()

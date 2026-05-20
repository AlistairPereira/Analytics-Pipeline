import json
from pathlib import Path
import requests


API_URL = "https://api.openligadb.de/getmatchdata/bl1/2025"

RAW_DATA_DIR = Path("data/raw")
OUTPUT_FILE = RAW_DATA_DIR / "bundesliga_matches_2025.json"


def fetch_bundesliga_matches():
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    print("Fetching Bundesliga data...")

    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    data = response.json()

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    print(f"Data saved successfully: {OUTPUT_FILE}")
    print(f"Total matches fetched: {len(data)}")


if __name__ == "__main__":
    fetch_bundesliga_matches()
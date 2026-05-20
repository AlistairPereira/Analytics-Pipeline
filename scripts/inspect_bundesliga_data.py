import json
from pathlib import Path
from pprint import pprint


RAW_FILE = Path("data/raw/bundesliga_matches_2025.json")


def inspect_data():
    with open(RAW_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    print(f"Total matches: {len(data)}")

    print("\nFirst match keys:")
    print(data[0].keys())

    print("\nFirst match sample:")
    pprint(data[0])


if __name__ == "__main__":
    inspect_data()
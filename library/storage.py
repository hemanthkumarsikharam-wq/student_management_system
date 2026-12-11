import json
from pathlib import Path

FILE_NAME = Path(__file__).resolve().parent.parent / "data" / "library.json"


def load_data():
    if not FILE_NAME.exists():
        return {"items": [], "members": []}

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            return {"items": [], "members": []}
        data.setdefault("items", [])
        data.setdefault("members", [])
        return data
    except json.JSONDecodeError:
        return {"items": [], "members": []}


def save_data(data):
    FILE_NAME.parent.mkdir(parents=True, exist_ok=True)
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
import json
import os

FILE_NAME = "data/library.json"


def load_data():

    if not os.path.exists(FILE_NAME):
        return {"items": [], "members": []}

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return {"items": [], "members": []}


def save_data(data):

    os.makedirs("data", exist_ok=True)

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
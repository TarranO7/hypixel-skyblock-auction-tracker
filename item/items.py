import json
from item.refresh_items import refresh_items

def load_items() -> dict:
    try:
        with open("items.json", "r") as f:
            items = json.load(f)
    except FileNotFoundError:
        refresh_items()
        with open("items.json", "r") as f:
            items = json.load(f)
    return items
ITEMS = load_items()
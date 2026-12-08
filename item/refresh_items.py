import requests, json

def refresh_items() -> None:
    """
    Refreshes the item data, only needs to be ran if there is an update
    """
    r = requests.get(url="https://api.hypixel.net/v2/resources/skyblock/items").json()["items"]
    data = {}
    for item in r:
        data[item["name"]] = {"tier" : item.get("tier", "UNKNOWN")}

    with open("items.json", "w") as f:
        json.dump(data, f, indent=2)

if __name__ == "__main__":
    refresh_items()
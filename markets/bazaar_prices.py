import requests, json, time
from pprint import pp
URL = "https://api.hypixel.net/v2/skyblock/bazaar"

def refresh_bazaar():
    bazaar = {} #{item : {sell_price : 100, buy_price : 100}}
    r = requests.get(url=URL).json() #get all bazaar data
    last_updated = r["lastUpdated"]
    products = r["products"]
    bazaar["refresh_at"] = last_updated+60
    for item in products:
        data = products[item]
        sell_price = data["quick_status"]["sellPrice"]
        buy_price = data["quick_status"]["buyPrice"]
        bazaar[item] = {"sell_price" : sell_price, "buy_price" : buy_price}
    with open("bazaar.json", "w") as f:
        json.dump(bazaar, f, indent=4)

def load_bazaar():    
    try:
        with open("bazaar.json", "r") as f:
            bazaar = json.load(f)
    except FileNotFoundError:
        refresh_bazaar()
        with open("bazaar.json", "r") as f:
            bazaar = json.load(f)
    return bazaar



def get_bazaar_price(item: str) -> float:
    bazaar = load_bazaar()
    if bazaar.get("refresh_at", 0) < time.time():
            refresh_bazaar()
            bazaar = load_bazaar() #new data
    item_id = item.replace(" ", "_").upper() #turn name into id, "Sharpness 5" -> "SHARPNESS_5"

    for start in ("", "ENCHANTMENT_", "ENCHANTMENT_ULTIMATE_"):
        price = bazaar.get(start + item_id)   # None if missing
        if price is not None:
            return price["buy_price"]

    print(f"CANT FIND PRICE OF {item_id}")
    return 0



import requests, json
from item.item_data import remove_auctions

URL = "https://api.hypixel.net/v2/skyblock/auctions"

def get_bin_auctions() -> list:
    """
    returns every bin auction on the first page of the auction house
    """
    r = requests.get(url=URL).json()["auctions"] #list of all auctions
    bin_auctions = []
    bins = remove_auctions(r) #remove all non BIN listings
    return bins #list of auctions as dicts




import requests, json
from time import time
from markets.bazaar_prices import get_bazaar_price
from item.refresh_items import refresh_items
from item.items import ITEMS
URL = "https://api.hypixel.net/v2/skyblock/auctions"


def remove_reforge(name: str) -> str:
    """"Suspicious Livid Dagger" -> "Livid Dagger" """
    if name in ITEMS: #no reforge
        return name
    if " " in name:
        stripped = name.split(" ", 1)[1]  #remove reforge
        if stripped in ITEMS:
            return stripped
    return name

def clean_name(name: str) -> str:
    return (remove_reforge(name.strip(" ✪➊➋➌➍➎"))) #remove unneccessary detail



def remove_auctions(auctions : list) -> list:
    """remove all auctions that are not Buy It Nows"""
    bins = []
    for auction in auctions:
        if auction["bin"]:
            bins.append(auction)
    return bins



ah_data = {}

def refresh_auction_house() -> dict:
    """scans every page of the auction house and saves {item name: lowest BIN price}"""
    first = requests.get(URL).json()
    lowest = {}
    for page in range(first["totalPages"]):
        if page == 0:
            data = first["auctions"]
        else:
            data = requests.get(URL, params={"page": page}).json()["auctions"]
        for auction in remove_auctions(data):
            name = clean_name(auction["item_name"])
            price = auction["starting_bid"]
            if name not in lowest or price < lowest[name]:
                lowest[name] = price

    ah = {"refresh_at": time() + 60, "prices": lowest}
    with open("auction_house.json", "w") as f:
        json.dump(ah, f)
    return ah


def get_auction_house() -> dict:
    """returns {item name: lowest BIN}, refreshing it if it's over a minute old"""
    global ah_data
    if ah_data.get("refresh_at", 0) >= time():
        return ah_data["prices"]               # fresh in memory

    try:
        with open("auction_house.json", "r") as f:
            ah_data = json.load(f)             # maybe fresh on disk
    except (FileNotFoundError, json.JSONDecodeError):
        ah_data = {}

    if ah_data.get("refresh_at", 0) < time():
        ah_data = refresh_auction_house()      # stale or missing, so rescan
    return ah_data["prices"]


def get_lowest_bin(item_name: str) -> float | None:
    """lowest BIN price of an item, or None if there are no listings"""
    return get_auction_house().get(clean_name(item_name))


def clean_lore(lore: str) -> str:
    """removes §_ from the lore of an auction"""
    clean = lore
    for i in range(lore.count("§")):
        pos = clean.find("§")
        clean = clean[:pos] + clean[pos + 2:]
    return clean

def get_enchants(lore : str) -> list:
    enchants = []
    important_enchants ={'Crop Fever V': ' Crop Fever 5', ' Crop Fever IV': 'Crop Fever 4', 'Crop Fever III': 'Crop Fever 3', 'Turbo Rose V': 'Turbo Rose 5', 'Crop Fever II': 'Crop Fever 2', 'Crop Fever I': 'Crop Fever 1', 'Turbo Rose IV': 'Turbo Rose 4', 'Turbo Rose III': 'Turbo Rose 3', 'Corruption V': 'Corruption 5', 'Corruption IV': 'Corruption 4', 'Cayenne V': 'Cayenne 5', 'Cayenne IV': 'Cayenne 4', 'Turbo Moonflower II': 'Turbo Moonflower 2', 'Turbo Moonflower III': 'Turbo Moonflower 3', 'Turbo Moonflower IV': 'Turbo Moonflower 4', 'Turbo Moonflower V': 'Turbo Moonflower 5', 'Fire Aspect III': 'Fire Aspect 3', 'Big Brain V': 'Big Brain 5', 'Big Brain III': 'Big Brain 3', 'Thunderlord VII': 'Thunderlord 7', 'Looting New VII': 'Looting New 7', 'Turbo Warts V': 'Turbo Warts 5', 'Experience V': 'Experience 5', 'Experience IV': 'Experience 4', 'Delicate V': 'Delicate 5', 'Prosecute VI': 'Prosecute 6', 'Respite V': 'Respite 5', 'Hardened Mana X': 'Hardened Mana 10', 'Rend III': 'Rend 3', 'Scuba IV': 'Scuba 4', 'Scuba V': 'Scuba 5', 'Rend V': 'Rend 5', 'Harvesting VI': 'Harvesting 6', 'True Protection I': 'True Protection 1', 'Luck of the Sea VI': 'Luck of the Sea 6', 'Smarty Pants III': 'Smarty Pants 3', 'Smarty Pants II': 'Smarty Pants 2', 'Smarty Pants V': 'Smarty Pants 5', 'Smarty Pants IV': 'Smarty Pants 4', 'Ferocious Mana VIII': 'Ferocious Mana 8', 'Ferocious Mana IX': 'Ferocious Mana 9', 'Ferocious Mana VII': 'Ferocious Mana 7', 'Projectile Protection VII': 'Projectile Protection 7', 'Pesterminator IV': 'Pesterminator 4', 'Pesterminator V': 'Pesterminator 5', 'Small Brain V': 'Small Brain 5', 'Small Brain III': 'Small Brain 3', 'Small Brain IV': 'Small Brain 4', 'Dragon Hunter VI': 'Dragon Hunter 6', 'Magmarizer VI': 'Magmarizer 6', 'Turbo Wheat V': 'Turbo Wheat 5', 'Sugar Rush III': 'Sugar Rush 3', 'Sugar Rush II': 'Sugar Rush 2', 'Sugar Rush I': 'Sugar Rush 1', 'Growth VI': 'Growth 6', 'Growth VII': 'Growth 7', 'Last Stand V': 'Last Stand 5', 'Last Stand IV': 'Last Stand 4', 'Last Stand III': 'Last Stand 3', 'Quick Bite IV': 'Quick Bite 4', 'Quick Bite III': 'Quick Bite 3', 'Quick Bite II': 'Quick Bite 2', 'Quick Bite I': 'Quick Bite 1', 'Quick Bite V': 'Quick Bite 5', 'Smoldering VI': 'Smoldering 6', 'Critical VII': 'Critical 7', 'Toxophilite I': 'Toxophilite 1', 'Thunderbolt VII': 'Thunderbolt 7', 'Ice Cold IV': 'Ice Cold 4', 'Ice Cold III': 'Ice Cold 3', 'Ice Cold V': 'Ice Cold 5', 'Ice Cold II': 'Ice Cold 2', 'Ice Cold I': 'Ice Cold 1', 'Reiterate IV': 'Reiterate 4', 'Reiterate V': 'Reiterate 5', 'Reiterate II': 'Reiterate 2', 'Venomous VI': 'Venomous 6', 'Strong Mana X': 'Strong Mana 10', 'Absorb I': 'Absorb 1', 'Compact I': 'Compact 1', 'Ferocious Mana X': 'Ferocious Mana 10', 'Life Steal V': 'Life Steal 5', 'Life Steal IV': 'Life Steal 4', 'Turbo Mushrooms V': 'Turbo Mushrooms 5', 'Turbo Mushrooms IV': 'Turbo Mushrooms 4', 'Mana Vampire VI': 'Mana Vampire 6', 'Mana Vampire V': 'Mana Vampire 5', 'Mana Vampire VIII': 'Mana Vampire 8', 'Mana Vampire VII': 'Mana Vampire 7', 'Mana Vampire IX': 'Mana Vampire 9', 'the One IV': 'the One 4', 'Power VII': 'Power 7', 'Bobbin Time III': 'Bobbin Time 3', 'Bobbin Time IV': 'Bobbin Time 4', 'Bobbin Time V': 'Bobbin Time 5', 'Vampirism VI': 'Vampirism 6', 'Cultivating I': 'Cultivating 1', 'Soul Eater I': 'Soul Eater 1', 'Soul Eater III': 'Soul Eater 3', 'Soul Eater II': 'Soul Eater 2', 'Soul Eater V': 'Soul Eater 5', 'Green Thumb V': 'Green Thumb 5', 'Green Thumb I': 'Green Thumb 1', 'Flash I': 'Flash 1', 'Green Thumb II': 'Green Thumb 2', 'Green Thumb III': 'Green Thumb 3', 'Flash IV': 'Flash 4', 'Green Thumb IV': 'Green Thumb 4', 'Flash III': 'Flash 3', 'First Strike V': 'First Strike 5', 'Flash V': 'Flash 5', 'Fatal Tempo III': 'Fatal Tempo 3', 'Fatal Tempo I': 'Fatal Tempo 1', 'Fatal Tempo II': 'Fatal Tempo 2', 'Cleave VI': 'Cleave 6', 'Giant Killer VI': 'Giant Killer 6', 'Giant Killer VII': 'Giant Killer 7', 'Triple Strike V': 'Triple Strike 5', 'Turbo Carrot IV': 'Turbo Carrot 4', 'Turbo Carrot III': 'Turbo Carrot 3', 'Turbo Carrot V': 'Turbo Carrot 5', 'Turbo Cane IV': 'Turbo Cane 4', 'Turbo Cane III': 'Turbo Cane 3', 'Turbo Cane V': 'Turbo Cane 5', 'Petalfall I': 'Petalfall 1', 'Petalfall IV': 'Petalfall 4', 'Petalfall V': 'Petalfall 5', 'Petalfall II': 'Petalfall 2', 'Petalfall III': 'Petalfall 3', 'Execute VI': 'Execute 6', 'Cubism VI': 'Cubism 6', 'Smite VI': 'Smite 6', 'Hecatomb I': 'Hecatomb 1', 'Wisdom V': 'Wisdom 5', 'Wisdom II': 'Wisdom 2', 'Protection VII': 'Protection 7', 'Protection VI': 'Protection 6', 'Karma V': 'Karma 5', 'Karma IV': 'Karma 4', 'Karma III': 'Karma 3', 'Lapidary IV': 'Lapidary 4', 'Lapidary III': 'Lapidary 3', 'Turbo Cactus V': 'Turbo Cactus 5', 'Turbo Cactus IV': 'Turbo Cactus 4', 'Lapidary V': 'Lapidary 5', 'Turbo Melon V': 'Turbo Melon 5', 'Sharpness VII': 'Sharpness 7', 'Sharpness VI': 'Sharpness 6', 'Strong Mana VII': 'Strong Mana 7', 'Strong Mana VI': 'Strong Mana 6', 'Strong Mana V': 'Strong Mana 5', 'Strong Mana IV': 'Strong Mana 4', 'Strong Mana III': 'Strong Mana 3', 'Strong Mana II': 'Strong Mana 2', 'Combo IV': 'Combo 4', 'Strong Mana IX': 'Strong Mana 9', 'Strong Mana VIII': 'Strong Mana 8', 'Hardened Mana VII': 'Hardened Mana 7', 'Hardened Mana VI': 'Hardened Mana 6', 'Hardened Mana IX': 'Hardened Mana 9', 'Hardened Mana VIII': 'Hardened Mana 8', 'Paleontologist V': 'Paleontologist 5', 'Mana Vampire X': 'Mana Vampire 10', 'Caster VI': 'Caster 6', 'Overload V': 'Overload 5', 'Overload IV': 'Overload 4', 'Overload III': 'Overload 3', 'Overload II': 'Overload 2', 'Overload I': 'Overload 1', 'Fire Protection VII': 'Fire Protection 7', 'Stealth II': 'Stealth 2', 'Stealth III': 'Stealth 3', 'Stealth I': 'Stealth 1', 'Stealth IV': 'Stealth 4', 'Stealth V': 'Stealth 5', 'Dedication II': 'Dedication 2', 'Dedication IV': 'Dedication 4', 'Dedication III': 'Dedication 3', 'Ultimate Wise III': 'Ultimate Wise 3', 'Ultimate Wise V': 'Ultimate Wise 5', 'Charm III': 'Charm 3', 'Charm IV': 'Charm 4', 'Charm V': 'Charm 5', 'Feast III': 'Feast 3', 'Feast I': 'Feast 1', 'Feast V': 'Feast 5', 'Feast IV': 'Feast 4', 'Quantum IV': 'Quantum 4', 'Quantum V': 'Quantum 5', 'Replenish I': 'Replenish 1', 'Quantum III': 'Quantum 3', 'Swarm V': 'Swarm 5', 'Swarm III': 'Swarm 3', 'Swarm IV': 'Swarm 4', 'Swarm I': 'Swarm 1', 'Swarm II': 'Swarm 2', 'Chimera I': 'Chimera 1', 'Chimera V': 'Chimera 5', 'Chimera IV': 'Chimera 4', 'Chimera III': 'Chimera 3', 'Chimera II': 'Chimera 2', 'Feather Falling X': 'Feather Falling 10', 'Bug Blender IV': 'Bug Blender 4', 'Bug Blender V': 'Bug Blender 5', 'Habanero Tactics IV': 'Habanero Tactics 4', 'Blast Protection VII': 'Blast Protection 7', 'Habanero Tactics V': 'Habanero Tactics 5', 'Sunset IV': 'Sunset 4', 'Sunset III': 'Sunset 3', 'Sunset V': 'Sunset 5', 'Sunset II': 'Sunset 2', 'Pristine I': 'Pristine 1', 'Pristine II': 'Pristine 2', 'Pristine V': 'Pristine 5', 'Pristine III': 'Pristine 3', 'Pristine IV': 'Pristine 4', 'Bug Blender II': 'Bug Blender 2', 'Bug Blender III': 'Bug Blender 3', 'Bug Blender I': 'Bug Blender 1', 'Piscary VI': 'Piscary 6', 'Tabasco III': 'Tabasco 3', 'Tabasco II': 'Tabasco 2', 'Titan Killer VII': 'Titan Killer 7', 'Turbo Pumpkin III': 'Turbo Pumpkin 3', 'Turbo Pumpkin IV': 'Turbo Pumpkin 4', 'Turbo Pumpkin V': 'Turbo Pumpkin 5', 'Expertise I': 'Expertise 1', 'Turbo Sunflower V': 'Turbo Sunflower 5', 'Turbo Sunflower II': 'Turbo Sunflower 2', 'Turbo Sunflower IV': 'Turbo Sunflower 4', 'Turbo Sunflower III': 'Turbo Sunflower 3', 'Champion I': 'Champion 1', 'Respiration IV': 'Respiration 4', 'One For All I': 'One For All 1', 'Snipe IV': 'Snipe 4', 'Reflection V': 'Reflection 5', 'Reflection IV': 'Reflection 4', 'Forest Pledge V': 'Forest Pledge 5', 'Forest Pledge IV': 'Forest Pledge 4', 'Bank V': 'Bank 5', 'Legion I': 'Legion 1', 'Legion II': 'Legion 2', 'Legion V': 'Legion 5', 'Forest Pledge III': 'Forest Pledge 3', 'Reflection I': 'Reflection 1', 'Legion III': 'Legion 3', 'Reflection III': 'Reflection 3', 'Reflection II': 'Reflection 2', 'Legion IV': 'Legion 4', 'Prosperity III': 'Prosperity 3', 'Prosperity II': 'Prosperity 2', 'Prosperity V': 'Prosperity 5', 'Prosperity IV': 'Prosperity 4', 'Counter Strike V': 'Counter Strike 5', 'Rejuvenate V': 'Rejuvenate 5', 'Vicious III': 'Vicious 3', 'Rejuvenate IV': 'Rejuvenate 4', 'Vicious V': 'Vicious 5', 'Refrigerate V': 'Refrigerate 5', 'Inferno I': 'Inferno 1', 'Refrigerate I': 'Refrigerate 1', 'Inferno III': 'Inferno 3', 'Inferno II': 'Inferno 2', 'Refrigerate II': 'Refrigerate 2', 'Refrigerate III': 'Refrigerate 3', 'Inferno V': 'Inferno 5', 'Refrigerate IV': 'Refrigerate 4', 'Inferno IV': 'Inferno 4', 'Tidal III': 'Tidal 3', 'Tidal II': 'Tidal 2', 'Tidal I': 'Tidal 1', 'Syphon V': 'Syphon 5', 'Syphon IV': 'Syphon 4', 'Scavenger V': 'Scavenger 5', 'Transylvanian V': 'Transylvanian 5', 'Transylvanian IV': 'Transylvanian 4', 'Turbo Potato III': 'Turbo Potato 3'}
    lore_data = set(lore.replace("\n", ", ").split(", "))
    for data in lore_data:
        if data in important_enchants:
            enchants.append(important_enchants[data])
    return enchants

def get_default_rarity(item_name : str) -> str | None:
    """takes the item name and finds its base rarity"""
    item_name = clean_name(item_name)
    item = ITEMS.get(item_name, None)
    if item is None and " " in item_name:
        item_name = item_name[item_name.find(" ")+1:]
        item = ITEMS.get(item_name, None)
    if item:
        return item["tier"]
    return None

def get_master_stars(item_name : str) -> list:
    """checks how which master stars are on an item and returns the ones that are found"""
    mstars = "➊➋➌➍➎"
    star_names = {"➊": "FIRST_MASTER_STAR", "➋": "SECOND_MASTER_STAR", "➌" : "THIRD_MASTER_STAR","➍" : "FOURTH_MASTER_STAR","➎": "FIFTH_MASTER_STAR"}
    found = []
    for char in mstars:
        if char in item_name:
            found.append(star_names[char])
    return found

def estimate_price(auction: dict) -> float | None:
    """Takes in a single auction and returns an estimated price considering the lowest price of the item in the auction as well as other modifiers such as enchants"""
    item_name = auction["item_name"]

    base = get_lowest_bin(item_name)          # clean_name is already applied inside
    if base is None:
        return None                           # no listings to compare against
    price = base

    lore = clean_lore(auction["item_lore"])
    for enchant in get_enchants(lore):
        price += get_bazaar_price(enchant)    # adds all enchant prices

    for mstar in get_master_stars(item_name):
        price += get_bazaar_price(mstar)      # adds all master star prices

    auction_tier = auction.get("tier")
    default_tier = get_default_rarity(item_name)   # None if the item isn't found
    if auction_tier and default_tier and auction_tier != default_tier:
        price += get_bazaar_price("RECOMBOBULATOR_3000")   # recombobulated

    print(item_name, auction_tier, default_tier)
    return price





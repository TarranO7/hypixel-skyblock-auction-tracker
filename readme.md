# Hypixel SkyBlock Auction Tracker

A Python script that scans Buy It Now (BIN) auctions on the Hypixel SkyBlock auction house and tries to spot underpriced listings (flips).

For each auction it estimates a value from:

- the lowest BIN price of the same item
- bazaar prices for the item's valuable enchants
- bazaar prices for master stars
- the Recombobulator 3000, if the item has been recombobulated

If the estimated value is more than 1,000,000 coins above the asking price, the auction is printed.

> **Status:** unfinished. The data pipeline works, but the price estimates are not reliable yet. See [Known issues](#known-issues).

## Requirements

- Python 3.10 or newer
- `requests`

```bash
pip install requests
```

No API key is needed. The script only uses Hypixel's public endpoints:

- `/v2/skyblock/auctions`
- `/v2/skyblock/bazaar`
- `/v2/resources/skyblock/items`

## Usage

Run it from the project root, so the `item` and `markets` packages can be imported:

```bash
python main.py
```

On the first run it downloads the item list and bazaar prices and saves them as JSON files. Later runs reuse those files until they go out of date.

## Known issues

- **Self-comparison:** the lowest BIN for an item is often the auction being checked, so the estimate is just its own price plus its enchants, which can look like profit when it is not. A fix would be to keep the two cheapest prices per item and compare against the second when the first is the auction itself.
- **Double counting:** the lowest listing may already include enchants, and the bazaar prices are added on top of it.
- **Unexplained constant in estimates:** some runs showed an identical profit of about 11 million coins on unrelated items. The cause has not been tracked down. Printing each added price in `estimate_price` should show where it comes from.
- **Enchant names:** some dictionary keys come from bazaar IDs rather than in-game names and may not match the lore text (for example `Turbo-Wheat`, `Bobbin' Time`, `The One`, `Looting`).
- **Typos in the enchant dictionary:** there is a stray leading space in the `Crop Fever IV` key and the `Crop Fever V` value.
- **Master stars:** they are cumulative in game (➌ means stars 1 to 3), but only the star matching the symbol is currently added.
- **Pets and skins:** not supported. A pet's value depends on its level, rarity and held item, and these items should be skipped.
- **Only the first auction page is checked** for flips, although the lowest-price scan covers every page.
- **Not accounted for:** gemstones, Hot Potato Books, Fuming Potato Books, star levels, reforge value and other upgrades.

Treat the output as a list of candidates to check by hand, not as guaranteed profit.

## Ideas for improvement

- Price items by star level and reforge as well as name
- Skip pets, skins and other unsupported items
- Load the bazaar once per scan instead of once per lookup
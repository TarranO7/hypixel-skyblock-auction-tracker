from item.item_data import estimate_price
from markets.auction_data import get_bin_auctions
running = True
while running:
    auctions = get_bin_auctions()
    for auction in auctions:
        actual_price = auction["starting_bid"]
        estimated = estimate_price(auction)
        if estimated is None:
            continue
        difference = estimated - actual_price
        #print(f"difference: {difference}, Actual: {actual_price}, estimated: {estimated}")
        if difference > 10000000: #10,000,000 (nice profit)
            print(auction)
            print(difference)

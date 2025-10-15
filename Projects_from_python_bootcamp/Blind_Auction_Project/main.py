import art
print(art.logo)

bids = {}

while True:
    name = input("Enter your name: \n")
    price = int(input("Enter your bid: $\n"))
    bids[name] = price

    stop_function = input("Do you want to add more bids? (yes/no): \n")
    if stop_function.lower() == "no":
        print("Bidding has ended.")
        break


print("\n" * 50)

def find_highest_bidder(bid_records):
    highest_bidder = ""
    highest_bid = 0
    for key, value in bid_records.items():
        if value > highest_bid:
            highest_bid = value
            highest_bidder = key
    return highest_bidder, highest_bid

winner, winning_bid = find_highest_bidder(bids)

print(f"The highest bidder is {winner} with a bid of ${winning_bid}")
print("Final bids: ", bids)

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
import art
import random

print(art.logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def dealer_card():
    card = random.choice(cards)
    return card


def player_card():
    card1 = random.choice(cards)
    return card1


# Function to adjust Ace (11) to 1 if needed
def adjust_for_ace(score):
    while score > 21 and 11 in cards:
        score -= 10
    return score


dealer_score = 0
player_score = 0

while True:
    game_start = input("Do you want to play a game of blackjack? Type 'y' or 'n':\n")

    if game_start.lower() == "n":
        print("Thank you for playing!")
        break
    elif game_start.lower() == "y":
        player_score = 0
        dealer_score = 0

        while player_score <= 21:
            drawn_player_card = player_card()
            drawn_dealer_card = dealer_card()

            if drawn_player_card == 11 and player_score + 11 > 21:
                drawn_player_card = 1

            if drawn_dealer_card == 11 and dealer_score + 11 > 21:
                drawn_dealer_card = 1

            dealer_score += drawn_dealer_card
            player_score += drawn_player_card
            print(f"You draw: {drawn_player_card}")
            print(f"Dealer draw: {drawn_dealer_card}")
            print(f"Your score is: {player_score}")
            print(f"Dealer's score is: {dealer_score}")

            if player_score == 21:
                print("Blackjack!!! You win!")
                break

            if player_score > 21:
                print("You busted! You lose.")
                break

            continue_game = input("Do you want to draw another card? Type 'y' or 'n':\n")
            if continue_game.lower() != "y":
                break

        if player_score <= 21:
            while dealer_score < player_score:
                drawn_dealer_card = dealer_card()
                dealer_score += drawn_dealer_card
                print(f"Dealer draws: {drawn_dealer_card}")
                print(f"Dealer's score is: {dealer_score}")

            if dealer_score > 21:
                print("Dealer busts! You win!")
            elif dealer_score > player_score:
                print(f"Dealer wins with {dealer_score} against your {player_score}.")
            elif dealer_score < player_score:
                print(f"You win with {player_score} against dealer's {dealer_score}.")
            elif dealer_score == player_score:
                print(f"It's a tie! Both have {dealer_score}.")

            break
from game_data import data
import random
from art import logo, vs

person_to_compare2 = random.choice(data)
person_to_compare1 = random.choice(data)
score = 0

def never_match():
    """Ensure person_to_compare1 and person_to_compare2 are never the same."""
    global person_to_compare2
    person_to_compare2 = random.choice(data)
    while person_to_compare1 == person_to_compare2:  # Rechoose person_to_compare2 if it's the same as person_to_compare1
        person_to_compare2 = random.choice(data)

def count_points():
    """Increase the score and display it."""
    global score
    score += 1
    print(f"Correct! Your current score is: {score}")

def guess_the_followers():
    """Asks the user to guess who has more followers."""
    guess = input("Who has more followers? Type 'A' or 'B': \n").upper()
    if guess == 'A' and person_to_compare1['follower_count'] > person_to_compare2['follower_count']:
        count_points()
    elif guess == 'B' and person_to_compare2['follower_count'] > person_to_compare1['follower_count']:
        count_points()
    else:
        print("Wrong guess!")

def game():
    """Main game loop."""
    global person_to_compare1

    while score < 5:  # Continue game until the score reaches 5
        person_to_compare1 = person_to_compare2 # take the second person and place it first to compare
        never_match()  # Update person_to_compare2 to make sure it is not the same as person_to_compare1
        print(logo)
        print(f"Compare A: {person_to_compare1['name']}, a {person_to_compare1['description']} from {person_to_compare1['country']}.")
        print(vs)
        print(f"Compare B: {person_to_compare2['name']}, a {person_to_compare2['description']} from {person_to_compare2['country']}.")

        guess_the_followers()

    print(f"Game Over! Your final score is: {score}")
    print("Thanks for playing!")
    print("\n" * 20)

game()

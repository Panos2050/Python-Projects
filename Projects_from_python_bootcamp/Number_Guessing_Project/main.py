from art import logo
import random

def number_generator():
    random_number = random.randint(1, 100)
    return random_number

count = 10

def try_again():
    while True:
        start_again = input("Do you want to play again? 'yes' or 'no': ")
        if start_again.lower() == "yes":
            print("\n" * 20)
            find_the_number()
            break
        elif start_again.lower() == "no":
            print("Thanks for playing!")
            break
        else:
            print("Invalid input. Please choose 'yes' or 'no'.")

def find_the_number():

    global count
    number = number_generator()
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")

    difficulty = ''
    while difficulty.lower() not in ['easy', 'hard']:
        difficulty = input("Choose difficulty: 'easy' or 'hard':\n")
        if difficulty.lower() == 'easy':
            count = 10
            print("You have 10 attempts to find the number!")
        elif difficulty.lower() == 'hard':
            count = 5
            print("You have 5 attempts to find the number!")
        else:
            print("Invalid input. Please choose 'easy' or 'hard'.")

    while count > 0:
        try:
            guess = int(input(f"Make a guess ({count} attempts left): "))
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess == number:
            print("Congratulations! You've found the number!")
            break
        elif guess < number:
            print("Too low!")
            print("Guess again.")
        else:
            print("Too high!")
            print("Guess again.")

        count -= 1
        if count == 0:
            print("You've run out of attempts. You lost!")
        print("The number was", number)

    try_again()

find_the_number()
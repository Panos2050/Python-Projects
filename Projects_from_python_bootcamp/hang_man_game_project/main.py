import random
import hangman_words
import hangman_art

# TODO-1: - Update the word list to use the 'word_list' from hangman_words.py
word_list = hangman_words.word_list
lives = 6

# TODO-3: - Import the logo from hangman_art.py and print it at the start of the game.
logo = hangman_art.logo
print(logo)
chosen_word = random.choice(word_list)

stages = hangman_art.stages

# Initial placeholder to display the word to guess
placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess: " + placeholder)

game_over = False
correct_letters = []
false_letters = []

while not game_over:

    # TODO-6: - Update the code below to tell the user how many lives they have left.
    print(f"****************************{lives}/6 LIVES LEFT****************************")
    guess = input("Guess a letter: ").lower()

    # TODO-4: - If the user has entered a letter they've already guessed, print the letter and let them know.
    if guess in correct_letters or guess in false_letters:
        print(f"You've already guessed {guess}. Try again.")
        continue  # Skip the rest of the loop and ask for a new guess

    display = ""

    # Check if the guessed letter is in the word
    for letter in chosen_word:
        if letter == guess:
            display += letter
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    # If the guess was correct, add it to the correct_letters list
    if guess in chosen_word:
        correct_letters.append(guess)
    else:
        false_letters.append(guess)
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")

    # Display the current state of the word and incorrect letters
    print("Word to guess: " + display)
    print("Incorrect letters guessed: " + ", ".join(false_letters))

    # Check if the user has won
    if "_" not in display:
        game_over = True
        print("****************************YOU WIN****************************")

    # Check if the user has lost
    if lives == 0:
        game_over = True
        print("***********************YOU LOSE**********************")
        print(f"The word was {chosen_word}.")

    # Display the current stage of the hangman
    print(stages[lives])

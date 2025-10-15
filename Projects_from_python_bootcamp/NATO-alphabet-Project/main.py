import pandas as pd
# Load data
data = pd.read_csv("nato_phonetic_alphabet.csv")
# Create dictionary: {"A": "Alpha", ...}
nato_dict = {row.letter: row.code for _, row in data.iterrows()}
def generate_phonetic():
    try:
        # Get user input and convert to phonetic code
        user_input = input("Please enter a word: ").upper()
        code_message = [nato_dict[letter] for letter in user_input]
    except KeyError:
        print("Please provide only letters from A-Z.")
        generate_phonetic()
    else:
        print(code_message)
generate_phonetic()
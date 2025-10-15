import os

script_dir = os.path.dirname(__file__)


with open("messy_text.txt", "r") as file:
    raw_text = file.read()

cleaned_text = ' '.join(raw_text.split())

with open("cleaned_text.txt", "w") as file:
    file.write(cleaned_text)

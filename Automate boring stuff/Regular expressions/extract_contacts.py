import re

# Load the text
with open("sample_text.txt", "r") as file:
    text = file.read()

# Email regex
email_pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')

# Phone regex
phone_pattern = re.compile(r'''
    (?:\(?\d{3}\)?[\s-]?)?    # optional area code with or without parentheses
    \d{3}                     # first 3 digits
    -                         # separator
    \d{4}                     # last 4 digits
    (?:\s*(?:ext|x|ext\.)\s*\d{2,5})?  # optional extension
''', re.VERBOSE)

# Find matches
emails = email_pattern.findall(text)
phones = phone_pattern.findall(text)

# Display
print("📧 Emails:")
print(emails)

print("\n📞 Phone Numbers:")
print(phones)

import re

message = 'Call me 415-555-1011 tomorrow, or at 415-555-9999.'

# 1. Create a regex pattern for phone numbers
phoneRegex = re.compile(r'\d{3}-\d{3}-\d{4}')

# 2. Use the regex to find all matches in the message
matches = phoneRegex.findall(message)

# 3. Print each phone number found, or say none were found
if matches:
    for number in matches:
        print('Phone number found:', number)
else:
    print('Could not find any phone numbers.')

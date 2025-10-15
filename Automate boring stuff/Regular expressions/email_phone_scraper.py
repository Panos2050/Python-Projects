#! python3
import pyperclip, re

# Phone number regex
phoneRegex = re.compile(r'''
(
    (?:\d{3}|\(\d{3}\))?           # area code (optional)
    (?:\s|-)?                      # separator (optional)
    \d{3}                          # first 3 digits
    -                              # separator
    \d{4}                          # last 4 digits
    (?:\s*(?:ext|x|ext\.)\s*\d{2,5})?  # extension (optional)
)
''', re.VERBOSE)

# Email regex
emailRegex = re.compile(r''' 
[a-zA-Z0-9_.+]+     # name part
@                  # @ symbol
[a-zA-Z0-9_.+]+     # domain part
''', re.VERBOSE)

# Get clipboard text
text = pyperclip.paste()

# Find all matches
extractedPhone = phoneRegex.findall(text)
extractedEmail = emailRegex.findall(text)

# No [0] slicing here — they're already strings!
allPhoneNumbers = extractedPhone

# Combine and copy results
result = '\n'.join(allPhoneNumbers + extractedEmail)
print(result)
pyperclip.copy(result)

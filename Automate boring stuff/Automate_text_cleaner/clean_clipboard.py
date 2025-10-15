import pyperclip

# Get text from the clipboard
raw_text = pyperclip.paste()

# Clean the text: remove extra spaces, newlines, and tabs
cleaned_text = ' '.join(raw_text.split())

# Copy the cleaned text back to the clipboard
pyperclip.copy(cleaned_text)

print("✅ Cleaned text copied to clipboard!")

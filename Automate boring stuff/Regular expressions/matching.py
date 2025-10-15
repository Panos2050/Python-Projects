import re

# phoneregex = re.compile(r'(\d{3}-)?\d{3}-\d{4}')
# mo = phoneregex.search('My phone number is 123-456-7899')
# print(mo.group())

batregex = re.compile(r'bat(wo)+man')
mo = batregex.search('The adventure of batwoman')
if mo:
    print(mo.group())
else:
    print("No match found")

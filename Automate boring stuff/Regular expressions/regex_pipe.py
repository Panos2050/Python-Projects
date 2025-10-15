import re 
# phoneRegex = re.compile(r'(\d{3})-(\d{3})-(\d{4})')
# phoneRegex.search('My phone number is 415-555-4242')

# mo = phoneRegex.search('My phone number is 415-555-4242')
# print(mo.group())

batRegex = re.compile(r'bat(man|mobile|copter|bat)')
mo = batRegex.search("batmobile lost a wheel")
print(mo.group())
# Tip Calculator

print("Welcome to the Tip Calculator!")

# Ask for the total bill
bill = float(input("What was the total bill? €"))

# Ask for the tip percentage
tip_percent = int(input("What percentage tip would you like to give? 10, 12, or 15? "))

# Ask how many people will split the bill
people = int(input("How many people to split the bill? "))

# Calculate the total tip
tip_amount = (bill * tip_percent) / 100

# Total bill including tip
total_bill = bill + tip_amount

# Each person's share
share = total_bill / people

# Format the result to 2 decimal places
final_amount = "{:.2f}".format(share)

print(f"Each person should pay: €{final_amount}")


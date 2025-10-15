import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

print("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")
user_choice = int(input())
computer_choice = random.randint(0, 2)

if user_choice == 0 and computer_choice == 0:
    print(rock)
    print("Computer chose:", rock)
    print("It's a draw!")
    exit()
elif user_choice == 0 and computer_choice == 1:
    print(rock)
    print("Computer chose:", paper)
    print("You lose!")
    exit()
elif user_choice == 0 and computer_choice == 2:
    print(rock)
    print("Computer chose:", scissors)
    print("You win!")
    exit()
elif user_choice == 1 and computer_choice == 0:
    print(paper)
    print("Computer chose:", rock)
    print("You win!")
    exit()
elif user_choice == 1 and computer_choice == 1:
    print(paper)
    print("Computer chose:", paper)
    print("It's a draw!")
    exit()
elif user_choice == 1 and computer_choice == 2:
    print(paper)
    print("Computer chose:", scissors)
    print("You lose!")
    exit()
elif user_choice == 2 and computer_choice == 0:
    print(scissors)
    print("Computer chose:", rock)
    print("You lose!")
    exit()
elif user_choice == 2 and computer_choice == 1:
    print(scissors)
    print("Computer chose:", paper)
    print("You win!")
    exit()
elif user_choice == 2 and computer_choice == 2:
    print(scissors)
    print("Computer chose:", scissors)
    print("It's a draw!")
    exit()
else:
    print("Invalid input. Please try again.")
    exit()



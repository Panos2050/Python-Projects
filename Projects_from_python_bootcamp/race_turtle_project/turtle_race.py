from turtle import Screen
from turtle_class import Turtles
import random

# Set up screen
screen = Screen()
screen.setup(width=500, height=400)

# Ask user for a bet
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")

# Colors and start positions
colors = ["red", "blue", "green", "orange", "purple"]
y_positions = [-100, -50, 0, 50, 100]

# Create turtles
all_turtles = []
for i in range(5):
    new_turtle = Turtles(colors[i], (-200, y_positions[i]))
    all_turtles.append(new_turtle)

# Start race if user made a bet
is_race_on = False
if user_bet:
    is_race_on = True

while is_race_on:
    for turtle_obj in all_turtles:
        turtle = turtle_obj.turtle
        turtle.forward(random.randint(0, 10))

        if turtle.xcor() > 200:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet.lower():
                print(f"You've won! The {winning_color} turtle is the winner! 🏆")
            else:
                print(f"You've lost! The {winning_color} turtle won the race. 😢")

screen.exitonclick()

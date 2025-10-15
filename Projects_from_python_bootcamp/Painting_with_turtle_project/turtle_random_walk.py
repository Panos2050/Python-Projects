from turtle import Turtle, Screen
import random

tim = Turtle()
screen = Screen()
tim.shape("turtle")
tim.pensize(15)

# Set initial forward movement

colors = ["black", "red", "yellow", "purple", "green", "blue", "orange", "pink"]
direction = [0, 90, 180, 270]
tim.speed("fastest")

for _ in range(200):
    tim.color(random.choice(colors))
    tim.forward(30)
    tim.setheading(random.choice(direction))
from turtle import Turtle, Screen
import random

tim = Turtle()
screen = Screen()
screen.colormode(255)  # This enables RGB (0–255) support

tim.shape("turtle")
tim.pensize(15)
tim.speed("fastest")

direction = [0, 90, 180, 270]

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_colors = (r, g, b)
    return random_colors  # Now this works correctly

for _ in range(200):
    tim.color(random_color())
    tim.forward(30)
    tim.setheading(random.choice(direction))

screen.exitonclick()

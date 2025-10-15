from turtle import Screen, Turtle
import random

# Setup
screen = Screen()
screen.colormode(1.0)  # For RGB colors using values between 0 and 1
tim = Turtle()

# Movement
def move_right():
    new_heading = tim.heading() - 10
    tim.setheading(new_heading)


def move_left():
    new_heading = tim.heading() + 10
    tim.setheading(new_heading)


def move_up():
    tim.forward(10)

def move_down():
    tim.forward(10)

# Clear drawing
def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

# Toggle pen
def toggle_pen():
    if tim.isdown():
        tim.penup()
    else:
        tim.pendown()

# Random color
def random_color():
    r = random.random()
    g = random.random()
    b = random.random()
    tim.pencolor((r, g, b))

# Key bindings
screen.listen()
screen.onkey(move_right, "d")
screen.onkey(move_left, "a")
screen.onkey(move_down, "s")
screen.onkey(move_up, "w")
screen.onkey(clear, "c")
screen.onkey(toggle_pen, "p")
screen.onkey(random_color, "r")

# Keep window open
screen.exitonclick()

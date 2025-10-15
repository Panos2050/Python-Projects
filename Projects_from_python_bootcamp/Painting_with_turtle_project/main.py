from turtle import Turtle,Screen
import random

tim = Turtle()
tim.shape("turtle")
screen = Screen()

colors = ["black", "red", "yellow", "purple", "green", "blue", "orange", "pink"]

def draw_shape(num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        tim.forward(100)
        tim.right(angle)

for shape_state_n in range(3, 11):
    tim.color(random.choice(colors))
    draw_shape(shape_state_n)


screen.exitonclick()
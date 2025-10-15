from turtle import Turtle

class Turtles:
    def __init__(self, color, starting_point):
        self.turtle = Turtle()
        self.turtle.color(color)
        self.turtle.shape("turtle")
        self.turtle.penup()
        self.turtle.goto(starting_point)

import turtle
from turtle import Turtle


class Snake:
    def __init__(self):
        self.segments = []  # Holds the segments of the snake
        self.color = 'white'
        self.starting_position = [(0, 0), (-20, 0), (-40, 0)]  # Defined directly in the class
        self.create_snake(self.starting_position)
        self.head = self.segments[0]  # Keep track of the head for movement direction
        self.direction = "right"  # Default direction is right

    def create_snake(self, starting_position):
        """Create the initial snake with segments"""
        for position in starting_position:
            self.add_segment(position)


    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color(self.color)
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def move(self):
        """Move the snake body segments"""
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)

        # Direction to heading mapping
        direction_to_heading = {
            "up": 90,
            "down": 270,
            "left": 180,
            "right": 0
        }

        self.head.setheading(direction_to_heading[self.direction])  # Set the heading based on direction
        self.head.forward(20)  # Move the head forward

    def up(self):
        """Change direction to up"""
        if self.direction != "down":
            self.direction = "up"

    def down(self):
        """Change direction to down"""
        if self.direction != "up":
            self.direction = "down"

    def left(self):
        """Change direction to left"""
        if self.direction != "right":
            self.direction = "left"

    def right(self):
        """Change direction to right"""
        if self.direction != "left":
            self.direction = "right"

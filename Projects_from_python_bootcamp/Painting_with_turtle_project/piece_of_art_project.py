from turtle import Turtle, Screen
import random

tim = Turtle()
screen = Screen()
screen.colormode(255)
tim.hideturtle()
tim.shape("turtle")
tim.pensize(15)
tim.speed("fastest")
tim.penup()


color_list = [(166, 169, 29), (203, 164, 94), (199, 132, 155), (16, 106, 153), (156, 96, 39),
              (130, 156, 179), (192, 216, 224), (40, 135, 106), (145, 66, 105), (229, 198, 111),
              (227, 208, 214), (108, 166, 145), (172, 18, 11), (0, 103, 119), (94, 153, 81),
              (193, 78, 106), (229, 171, 189), (25, 61, 109), (171, 14, 30), (100, 129, 166),
              (151, 115, 109), (36, 80, 44), (64, 147, 181), (175, 202, 186), (28, 52, 94),
              (239, 198, 4), (169, 203, 210), (218, 180, 174)]

# Set the starting position
tim.setheading(225)
tim.forward(300)
tim.setheading(0)

number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)

screen.exitonclick()

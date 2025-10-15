from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(height=600, width=800)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)
screen.listen()

# Create paddles
l_paddle = Paddle((-350, 0))
r_paddle = Paddle((350, 0))

# Create ball and scoreboard
ball = Ball()
scoreboard = Scoreboard()

# Key flags
w_pressed = False
s_pressed = False
up_pressed = False
down_pressed = False

# Key down functions
def w_down():
    global w_pressed
    w_pressed = True

def s_down():
    global s_pressed
    s_pressed = True

def up_down():
    global up_pressed
    up_pressed = True

def down_down():
    global down_pressed
    down_pressed = True

# Key up functions
def w_up():
    global w_pressed
    w_pressed = False

def s_up():
    global s_pressed
    s_pressed = False

def up_up():
    global up_pressed
    up_pressed = False

def down_up():
    global down_pressed
    down_pressed = False

# Bind keys
screen.onkeypress(w_down, "w")
screen.onkeyrelease(w_up, "w")
screen.onkeypress(s_down, "s")
screen.onkeyrelease(s_up, "s")
screen.onkeypress(up_down, "Up")
screen.onkeyrelease(up_up, "Up")
screen.onkeypress(down_down, "Down")
screen.onkeyrelease(down_up, "Down")

# Game loop
game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Move paddles based on key state
    if w_pressed:
        l_paddle.go_up()
    if s_pressed:
        l_paddle.go_down()
    if up_pressed:
        r_paddle.go_up()
    if down_pressed:
        r_paddle.go_down()

    # Collision with top and bottom
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # Collision with paddles
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or (ball.distance(l_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    # Missed ball
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()
        if scoreboard.l_score == 5:
            scoreboard.game_over()
            game_is_on = False

    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()
        if scoreboard.r_score == 5:
            scoreboard.game_over()
            game_is_on = False

screen.exitonclick()

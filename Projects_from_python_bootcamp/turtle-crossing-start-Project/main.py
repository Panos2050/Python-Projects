import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)  # Disable automatic screen updates for smoother game
screen.title("Turtle Crossing")
screen.listen()

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.onkey(player.move, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    # Create new cars and move existing ones
    car_manager.create_car()
    car_manager.move_cars()

    # Check for collision with cars
    for car in car_manager.all_cars:
        if player.distance(car) < 20:  # Collision detection
            game_is_on = False
            scoreboard.goto(0, 0)  # Move the scoreboard to the center
            scoreboard.write("GAME OVER", align="center", font=("Courier", 30, "bold"))

    # Check if player reaches the top to level up
    if player.ycor() > player.finish_line_y:
        player.reset_position()  # Reset player position
        scoreboard.increase_level()  # Increase the level
        car_manager.level_up()  # Increase car speed

screen.exitonclick()
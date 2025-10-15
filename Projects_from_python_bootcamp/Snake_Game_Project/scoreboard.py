import csv
from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = self.load_high_score()  # Load the high score from the CSV file
        self.penup()
        self.hideturtle()
        self.color("white")
        self.goto(-220, 260)
        self.update_scoreboard()

    def load_high_score(self):
        try:
            # Try to open and read the high score from the CSV file
            with open("high_score.csv", mode="r", newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    return int(row[0])  # Assuming the high score is in the first column
        except FileNotFoundError:
            # If the file doesn't exist, return a default high score of 0
            return 0

    def save_high_score(self):
        # Save the high score to the CSV file
        with open("high_score.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([self.high_score])  # Write the high score as the first value

    def update_scoreboard(self):
        self.clear()  # Clears only the score
        self.goto(-220, 260)
        self.write(f"Score: {self.score}", align="center", font=("Courier", 24, "normal"))

    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER!", align="center", font=("Courier", 24, "normal"))

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()  # Update the score
        self.update_high_score()  # Update the high score (separate from score)

    def update_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()  # Save the new high score to the CSV file
        self.goto(150, 260)  # Position for high score
        self.write(f"High Score: {self.high_score}", align="center", font=("Courier", 24, "normal"))

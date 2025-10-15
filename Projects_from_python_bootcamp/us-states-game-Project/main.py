import turtle
import pandas
import time

# === Setup screen ===
screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

# === Load CSV data ===
data = pandas.read_csv("50_states.csv")
guessed_states = []

# === Timer config ===
TIME_LIMIT = 60  # seconds
start_time = time.time()

# === Timer turtle ===
timer = turtle.Turtle()
timer.hideturtle()
timer.penup()
timer.goto(-280, 250)

# === Function to update the timer ===
def update_timer():
    elapsed = int(time.time() - start_time)
    remaining = TIME_LIMIT - elapsed

    timer.clear()
    if remaining >= 0:
        timer.write(f"Time left: {remaining}s", align="left", font=("Arial", 14, "normal"))
        screen.ontimer(update_timer, 1000)  # schedule to run again in 1 second
    else:
        # Time's up!
        timer.goto(0, 0)
        timer.write("Time's up!", align="center", font=("Arial", 24, "bold"))

        # Show how many states were guessed
        timer.goto(0, -30)
        timer.write(f"You guessed {len(guessed_states)} states!", align="center", font=("Arial", 16, "normal"))

        # Print all guessed states under that
        guessed_string = ", ".join(guessed_states)
        timer.goto(0, -60)
        timer.write(guessed_string, align="center", font=("Arial", 10, "normal"))

# === Start the live countdown ===
update_timer()

# === Game loop ===
while len(guessed_states) < 50 and (time.time() - start_time) < TIME_LIMIT:
    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/50 States Correct",
        prompt="What's another State's name? (Type 'Exit' to quit)"
    )

    if answer_state is None or answer_state.lower() == "exit":
        break

    answer_state = answer_state.lower()
    state_data = data[data.state.str.lower() == answer_state]

    if not state_data.empty and state_data.state.item() not in guessed_states:
        guessed_states.append(state_data.state.item())
        writer = turtle.Turtle()
        writer.hideturtle()
        writer.penup()
        writer.goto(int(state_data.x), int(state_data.y))
        writer.write(state_data.state.item())

# === Save missed states ===
missing_states = [state for state in data.state if state not in guessed_states]
new_data = pandas.DataFrame(missing_states)
new_data.to_csv("states_to_learn.csv")

# === Keep window open ===
screen.mainloop()

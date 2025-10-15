import os
import pandas as pd
import turtle

# === Setup: get the folder where this script lives ===
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# === Load CSV file safely ===
csv_path = os.path.join(SCRIPT_DIR, "50_states.csv")

try:
    data = pd.read_csv(csv_path)
    print(data.head())  # Or whatever you want to do with the data
except FileNotFoundError:
    print(f"❌ CSV file not found: {csv_path}")

# === Load an image file for turtle ===
image_path = os.path.join(SCRIPT_DIR, "blank_states_img.gif")

if os.path.exists(image_path):
    screen = turtle.Screen()
    screen.title("U.S. States Game")
    screen.addshape(image_path)
    turtle.shape(image_path)
    # Optional: start your turtle app...
    screen.mainloop()
else:
    print(f"❌ Image not found: {image_path}")

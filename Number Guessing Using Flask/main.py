import os
import random
import sys

from dotenv import load_dotenv
from flask import Flask

load_dotenv()

MIN_NUMBER = 0
MAX_NUMBER = 9
DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"
PORT = os.getenv("PORT", "5000")

GIFS = {
    "home": "https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif",
    "high": "https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif",
    "low": "https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif",
    "correct": "https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif",
}

app = Flask(__name__)
secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)


def render_message(text, gif_url, color="inherit"):
    return f"<h1 style='color: {color}'>{text}</h1><img src='{gif_url}'/>"


@app.route("/")
def home():
    message = f"Guess a number between {MIN_NUMBER} and {MAX_NUMBER}"
    return render_message(message, GIFS["home"])


@app.route("/<int:guess>")
def guess_number(guess):
    if guess > secret_number:
        return render_message("Too high, try again!", GIFS["high"], "purple")
    if guess < secret_number:
        return render_message("Too low, try again!", GIFS["low"], "red")
    return render_message("You found me!", GIFS["correct"], "green")


@app.errorhandler(404)
def not_found(error):
    message = f"Add a whole number to the URL, like /{MIN_NUMBER + 1}"
    return render_message(message, GIFS["home"]), 404


if __name__ == "__main__":
    try:
        port = int(PORT)
    except ValueError:
        sys.exit(f"PORT must be a number, got '{PORT}'.")

    if DEBUG:
        print(f"Secret number: {secret_number}")

    app.run(debug=DEBUG, port=port)

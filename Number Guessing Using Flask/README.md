# Number Guessing Game (Flask)

A small Flask app where you guess a secret number by changing the URL. Visit `/5` to guess 5, and the page tells you whether you're too high, too low, or correct.

Built as part of the 100 Days of Code Python course (Day 54).

## Project structure

```
number-guessing-flask/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo and enter the folder:
   ```bash
    git clone https://github.com/manas-yenegure/python-mini-projects.git
    cd python-mini-projects
    cd "Number Guessing Using Flask"
    pip install flask
    python main.py
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create your `.env` file from the template:
   ```bash
   cp .env.example .env          # Windows: copy .env.example .env
   ```

   | Variable | Description |
   | --- | --- |
   | `FLASK_DEBUG` | `true` enables debug mode and prints the secret number in the terminal |
   | `PORT` | Port to run on (defaults to `5000`) |

## Usage

```bash
python main.py
```

Open http://127.0.0.1:5000/ and add your guess to the URL, for example http://127.0.0.1:5000/7.

The secret number is picked once when the server starts. Restart the app to get a new one. To change the range, edit `MIN_NUMBER` and `MAX_NUMBER` at the top of `main.py`.

## Never commit your `.env`

It's listed in `.gitignore`. Check `git status` before your first push.

# Cookie Clicker Bot

A Selenium bot that plays [Cookie Clicker](https://ozh.github.io/cookieclicker/) for you. It clicks the big cookie nonstop and, every few seconds, buys the most expensive upgrade it can afford. When time runs out, it prints your final cookie count.

## Project structure

```
cookie-clicker-bot/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9+
- Google Chrome (Selenium 4.6+ downloads the matching driver automatically)

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/<your-username>/cookie-clicker-bot.git
   cd cookie-clicker-bot
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Create your `.env`
   ```bash
   cp .env.example .env
   ```

## Configuration

All settings are optional. Defaults are used if a variable is missing.

| Variable | Default | What it does |
|---|---|---|
| `GAME_URL` | `https://ozh.github.io/cookieclicker/` | Where the game is hosted |
| `RUN_MINUTES` | `5` | How long the bot plays |
| `BUY_INTERVAL` | `5` | Seconds between upgrade purchases |

## Usage

```bash
python main.py
```

A Chrome window opens, picks English, and starts clicking. The browser closes when the run ends.

## Notes

- If the game's page layout changes, the element IDs and CSS selectors in `main.py` may need updating.
- Practice project from the 100 Days of Code course.
